from ball import Ball
from brick import Brick
from init import dt, root

ball1 = Ball(100, 100, 10, 'green')
brick1 = Brick(150, 125, 50, 50, 'red')


def animation():
    ball1.update([brick1])
    root.after(int(1000 * dt), animation)


animation()
root.mainloop()
