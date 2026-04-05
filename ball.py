from tkinter import NONE
from tkinter.constants import BOTH, VERTICAL, HORIZONTAL

import init


class Ball:
    def __init__(self, x, y, r, color):
        self.name = init.canvas.create_oval(x - r, y - r, x + r, y + r, fill=str(color))
        self.vx, self.vy = 0, 0
        self.X, self.Y = x, y
        self.R = r

    def update(self, bricks):
        self.X = self.X + self.vx * init.dt
        self.Y = self.Y + self.vy * init.dt
        init.canvas.moveto(self.name, self.X, self.Y)
        self.__update_speed_attraction()
        for brick in bricks:
            collision_type = self.check_collision(brick)
            if collision_type != NONE:
                self.__update_speed_collision(collision_type)
                brick.destruct()

    def __check_collision_hor(self, brick):
        if abs(self.X - brick.X) < self.R and self.Y + self.R > brick.Y and self.Y - self.R < brick.Y + brick.length:
            return True

        elif abs(
                self.X - brick.X - brick.length) < self.R and self.Y + self.R > brick.Y and self.Y - self.R < brick.Y + brick.length:
            return True
        else:
            return False

    def __check_collision_ver(self, brick):
        if abs(self.Y - brick.Y) < self.R and self.X + self.R > brick.X and self.X - self.R < brick.X + brick.length:
            brick.destruct()
            return True

        elif abs(
                self.Y - brick.Y - brick.height) < self.R and self.X + self.R > brick.X and self.X - self.R < brick.X + brick.length:
            brick.destruct()
            return True
        else:
            return False

    def __update_speed_collision(self, collision_type):  # TODO check this
        if collision_type == BOTH:
            self.vx, self.vy = -self.vy, -self.vx
        elif collision_type == VERTICAL:
            self.vy = -self.vy
        elif collision_type == HORIZONTAL:
            self.vx = -self.vx

    def __update_speed_attraction(self):
        self.vx -= init.weight * (self.X - init.MOUSE_X) / max(init.distance(init.MOUSE_X, init.MOUSE_Y, self.X, self.Y), 10)
        self.vy -= init.weight * (self.Y - init.MOUSE_Y) / max(init.distance(init.MOUSE_X, init.MOUSE_Y, self.X, self.Y), 10)

    def check_collision(self, brick):
        hor = self.__check_collision_hor(brick)
        ver = self.__check_collision_ver(brick)
        if hor and ver:
            return BOTH
        elif ver:
            return VERTICAL
        elif hor:
            return HORIZONTAL
        else:
            return NONE
