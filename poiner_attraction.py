import time
from tkinter import *

CANVAS_WIDTH, CANVAS_HEIGHT = 600, 600
root = Tk()
root.geometry('1000x1000')
root.title("gravity test")
canvas = Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, background='pink')
canvas.pack(anchor=CENTER, expand=YES)


def check_collision(H, L, R, corner_solver, border1, border2, v, axis1, axis2, t):
    min_dt = 10  # минимальное время с последнего столкновения
    if (abs(axis1 - border1) < R or abs(
            axis1 - border1 - L) < R) and axis2 + corner_solver > border2 and axis2 - corner_solver < border2 + H and t > min_dt:
        v = -v
        t = 0
    else:
        t = t + 1
    return v, t


x = 100
y = 100
R = 10
vx = 0
vy = 0
g = 10
dt = 1 / 100
kirpichX = 200
kirpichY = 200
L = 100
H = 100
ball = canvas.create_oval(x - R, y - R, x + R, y + R, fill='yellow', outline='yellow')
x0, y0 = 100, 100


#brick= canvas.create_rectangle(200, 200, 200+L, 200+H, fill='red')
canvas.create_rectangle(10, 10, 10+CANVAS_WIDTH-2*R, 10+CANVAS_HEIGHT-2*R, outline='blue')
obstacles=[[CANVAS_WIDTH-2*R, CANVAS_HEIGHT-2*R, 10, 10]]
def MouseUpdate(event):
    global x0, y0
    x0 = event.x
    y0 = event.y


def distance(x1, y1, x2, y2):
    return max(((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5, 15)


def update():
    global ball, x, y, vx, vy, g, dt, obstacles, x0, y0

    corner_solver = R / 2
    tx = 10 ** 6
    ty = 10 ** 6
    weight = 10 ** 6
    for i in obstacles:
        vx, tx = check_collision(i[1], i[0], R, corner_solver, i[2], i[3], vx, x, y, tx)
        vy, ty = check_collision(i[0], i[1], R, corner_solver, i[3], i[2], vy, y, x, ty)

    x = x + vx * dt
    y = y + vy * dt
    dist = distance(x, y, x0, y0)
    # dist=100
    vx = vx - weight * (x - x0) / dist ** 3 * dt
    vy = vy - weight * (y - y0) / dist ** 3 * dt

    canvas.moveto(ball, x-R, y-R)

    root.after(int(1000*dt), update)


canvas.bind("<Motion>", MouseUpdate)
update()
root.mainloop()
