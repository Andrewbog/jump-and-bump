import time
from tkinter import *

CANVAS_WIDTH, CANVAS_HEIGHT = 1000, 1000
root = Tk()
root.geometry('1000x1000')
root.title("gravity test")
canvas = Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, background='pink')
canvas.pack(anchor=CENTER, expand=YES)


'''def gravity(vx=100, vy=-100, g=100, x=200, y=200, dt=1 / 100):
    while y < 990 and x < 990:
        canvas.create_oval(x - 10, y + 10, x + 10, y - 10)
        x = x + vx * dt
        vy = vy + g * dt
        y = y + vy * dt + (g * dt ** 2) / 2'''



'''def gravity_and_kirpich(vx=15, vy=0, g=10, x=300, y=400, R=10, dt=1 / 100, kirpichX=370, kirpichY=500, L=2000, H=150):
    ball = canvas.create_oval(x - R, y + R, x + R, y - R, fill='yellow', outline='yellow')
    canvas.create_rectangle(kirpichX, kirpichY, kirpichX + L, kirpichY + H, fill='red')
    corner_solver = R / 2
    tx, ty = 10 ** 6, 10 ** 6
    while y < CANVAS_HEIGHT - R and x < CANVAS_WIDTH - R:

        vx, tx = check_collision(H, L, R, corner_solver, kirpichX, kirpichY, vx, x, y, tx)
        vy, ty = check_collision(L, H, R, corner_solver, kirpichY, kirpichX, vy, y, x, ty)



        x = x + vx * dt
        vy = vy + g * dt
        y = y + vy * dt'''


def check_collision(H, L, R, corner_solver, border1, border2, v, axis1, axis2, t):
    min_dt = 10  # минимальное время с последнего столкновения
    if (abs(axis1 - border1) < R or abs(
            axis1 - border1 - L) < R) and axis2 + corner_solver > border2 and axis2 - corner_solver < border2 + H and t > min_dt:
        v = -v
        t = 0
    else:
        t = t + 1
    return v, t
x=100
y=100
R=10
vx=25
vy=-25
g=10
dt=1/10
kirpichX=200
kirpichY=200
L=100
H=100
ball = canvas.create_oval(x - R, y + R, x + R, y - R, fill='yellow', outline='yellow')
brick= canvas.create_rectangle(200, 200, 200+L, 200+H, fill='red')
obstacles=[[L, H, 200, 200], [CANVAS_WIDTH-2*R, CANVAS_HEIGHT-2*R, 10, 10]]
def update():
    global ball, x, y, vx, vy, g, dt, obstacles
    corner_solver = R / 2
    tx=10**6
    ty=10**6
    for i in obstacles:
        vx, tx = check_collision(i[1], i[0], R, corner_solver, i[2], i[3], vx, x, y, tx)
        vy, ty = check_collision(i[0], i[1], R, corner_solver, i[3], i[2], vy, y, x, ty)
    x = x + vx * dt
    vy = vy + g * dt
    y = y + vy * dt
    canvas.moveto(ball, x, y)


    root.after(10, update)

update()
#gravity_and_kirpich()
root.mainloop()
