from tkinter import *
from tkinter.messagebox import showwarning, askyesno
from math import exp

def series_y():
    eps = 0.0001
    lfun = []
    x = Xmin
    while x <= Xmax:
        an = 1.0
        s = an
        n = 1
        while abs(an) > eps:
            an *= -(x**2) / n
            s += an
            n += 1
        lfun.append((x, s))
        x += 1 / Kx
    return lfun

def exact_z():
    lfun = []
    x = Xmin
    while x <= Xmax:
        lfun.append((x, exp(-(x**2)) + dY))
        x += 1 / Kx
    return lfun

def get_data():
    global Xmax, Xmin, Ymax, Ymin, dX, dY, Kx, Ky
    try:
        txmax = float(ent3.get())
        txmin = float(ent2.get())
        tymax = float(ent5.get())
        tymin = float(ent4.get())
        tdx = float(ent6.get())
        tdy = float(ent7.get())
    except ValueError:
        showwarning("Ошибка", "Введите корректные числа.")
        return False

    if txmin >= txmax or tymin >= tymax or tdx <= 0:
        showwarning("Ошибка", "Требуется: Xmax > Xmin, Ymax > Ymin, Шаг > 0")
        return False

    Xmax, Xmin, Ymax, Ymin, dX, dY = txmax, txmin, tymax, tymin, tdx, tdy
    Kx = MaxX / abs(Xmax - Xmin)
    Ky = MaxY / abs(Ymax - Ymin)
    return True

def plot_xy():
    cv.create_rectangle(5, 5, MaxX - 5, MaxY - 5, fill="white", outline="green", width=2)
    y = Ymin
    y_pix = MaxY
    flg = False
    while y < Ymax:
        ty = str(round(y, 2))
        cv.create_line(0, y_pix, 10, y_pix, fill="black", width=2)
        cv.create_line(MaxX - 10, y_pix, MaxX, y_pix, fill="black", width=2)
        if flg:
            cv.create_text(15, y_pix, text=ty, anchor=W)
            cv.create_text(MaxX - 15, y_pix, text=ty, anchor=E)
        y += dX
        y_pix -= dX * Ky
        flg = not flg

    x = Xmin
    x_pix = 0
    flg = False
    while x < Xmax:
        tx = str(round(x, 2))
        cv.create_line(x_pix, 0, x_pix, 10, fill="black", width=2)
        cv.create_line(x_pix, MaxY, x_pix, MaxY - 10, fill="black", width=2)
        if flg:
            cv.create_text(x_pix, 15, text=tx, anchor=N)
            cv.create_text(x_pix, MaxY - 15, text=tx, anchor=S)
        x += dX
        x_pix += dX * Kx
        flg = not flg

def fdraw(func, color):
    lpix = [(Kx * (xu - Xmin), MaxY - Ky * (yu - Ymin)) for xu, yu in func()]
    if len(lpix) > 1:
        cv.create_line(lpix, fill=color, width=2)

def draw(event=None):
    if not get_data():
        return
    cv.delete("all")
    plot_xy()
    fdraw(series_y, "blue")
    fdraw(exact_z, "red")

def window_deleted():
    if askyesno("Выход", "Завершить работу?"):
        root.destroy()

def show_xy(event):
    global ID1, ID2
    x, y = event.x, event.y
    ent0.delete(0, END)
    ent1.delete(0, END)
    ent0.insert(0, str(round(Xmin + x / Kx, 2)))
    ent1.insert(0, str(round(Ymin + (MaxY - y) / Ky, 2)))
    cv.delete(ID1)
    cv.delete(ID2)
    ID1 = cv.create_line(0, y, MaxX, y, dash=(3, 5))
    ID2 = cv.create_line(x, 0, x, MaxY, dash=(3, 5))

root = Tk()
root.title("Лаб 8: Графики функций (Вариант 8)")
root.protocol("WM_DELETE_WINDOW", window_deleted)
root.resizable(False, False)

Kp = 0.7
MaxX = int(root.winfo_screenwidth() * Kp)
MaxY = int(root.winfo_screenheight() * Kp)

cv = Canvas(root, width=MaxX, height=MaxY, bg="white")
cv.grid(row=0, columnspan=9)
cv.bind("<Button-1>", show_xy)

Xmin, Xmax = -3.0, 3.0
Ymin, Ymax = -0.5, 2.5
dY, dX = 0.5, 0.5
ID1, ID2 = 0, 0
Kx = MaxX / abs(Xmax - Xmin)
Ky = MaxY / abs(Ymax - Ymin)

labels = [
    ("X:", 1, 0), ("Y:", 2, 0),
    ("Xmin:", 1, 2), ("Xmax:", 1, 4),
    ("Ymin:", 2, 2), ("Ymax:", 2, 4),
    ("Шаг меток:", 1, 6), ("Смещение b:", 2, 6)
]
for text, r, c in labels:
    Label(root, text=text, width=11, fg="blue").grid(row=r, column=c, sticky="e")

entries = []
defaults = [0, 0, Xmin, Xmax, Ymin, Ymax, dX, dY]
coords = [(1, 1), (2, 1), (1, 3), (1, 5), (2, 3), (2, 5), (1, 7), (2, 7)]
for val, (r, c) in zip(defaults, coords):
    e = Entry(root, width=7)
    e.grid(row=r, column=c)
    e.insert(0, str(val))
    entries.append(e)

ent0, ent1, ent2, ent3, ent4, ent5, ent6, ent7 = entries

btn1 = Button(root, width=18, bg="#ccc", text="Рисовать")
btn1.grid(row=1, column=8)
btn1.bind("<Button-1>", draw)

btn2 = Button(root, width=18, bg="#ccc", text="Выход")
btn2.grid(row=2, column=8)
btn2.bind("<Button-1>", lambda e: window_deleted())

draw()
root.mainloop()
