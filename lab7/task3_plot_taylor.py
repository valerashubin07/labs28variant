import turtle as tr

def taylor_val(x, eps=1e-3):
    an = 1.0
    s = an
    n = 1
    while True:
        an = an * x * (n + 3) / n
        s += an
        if abs(an) < eps:
            break
        n += 1
    return s

def main():
    ax = [-0.8, 0.8]
    ay = [-2, 15]
    screen = tr.Screen()
    dx_px = int(screen.window_width() * 0.8)
    tr.setup(dx_px, int(dx_px * 0.75))
    tr.setworldcoordinates(ax[0] - 0.1, ay[0], ax[1] + 0.1, ay[1])
    tr.title("Лаб 7.3 - График ряда (1-x)^(-4)")
    tr.ht()
    tr.tracer(0, 0)

    tr.color("blue")
    tr.up(); tr.goto(ax[0] - 0.1, 0); tr.down(); tr.goto(ax[1] + 0.1, 0)
    tr.up(); tr.goto(0, ay[0]); tr.down(); tr.goto(0, ay[1])

    tr.color("red")
    tr.width(3)
    x = ax[0]
    dx = (ax[1] - ax[0]) / 400
    tr.up()
    while x <= ax[1]:
        y = taylor_val(x)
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
