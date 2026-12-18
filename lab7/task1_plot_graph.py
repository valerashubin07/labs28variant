import math
import turtle as tr

def fun1(x):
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

def main():
    ax = [-8, 11]
    ay = [-5, 4]
    screen = tr.Screen()
    dx_px = int(screen.window_width() * 0.8)
    dy_px = int(dx_px / ((ax[1] - ax[0]) / (ay[1] - ay[0])))
    tr.setup(dx_px, dy_px)
    tr.setworldcoordinates(ax[0], ay[0], ax[1], ay[1])
    tr.title("Лаб 7.1 - График функции (Вариант 28)")
    tr.ht()
    tr.tracer(0, 0)

    tr.color("blue")
    tr.width(2)
    tr.up(); tr.goto(ax[0], 0); tr.down(); tr.goto(ax[1], 0)
    tr.up(); tr.goto(0, ay[0]); tr.down(); tr.goto(0, ay[1])

    tr.color("green")
    tr.width(3)
    dx = (ax[1] - ax[0]) / 1000
    x = ax[0]
    tr.up()
    while x <= ax[1]:
        y = fun1(x)
        if ay[0] <= y <= ay[1]:
            tr.goto(x, y)
            tr.down()
        else:
            tr.up()
        x += dx

    tr.update()
    tr.done()

if __name__ == "__main__":
    main()
