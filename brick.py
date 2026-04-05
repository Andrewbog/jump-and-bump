import random

from init import CANVAS_WIDTH, CANVAS_HEIGHT, canvas, root


class Brick:
    def __init__(self, x, y, L, H, color):
        self.name = canvas.create_rectangle(x, y, x + L, y + H, fill=str(color))
        self.X = x
        self.Y = y
        self.length = L
        self.height = H

    def destruct(self):
        self.X = CANVAS_WIDTH + 1
        self.Y = CANVAS_HEIGHT + 1
        canvas.moveto(self.name, self.X, self.Y)
        root.after(50, self.spawn)

    def spawn(self):  # TODO brick should NOT spawn too close to the ball
        self.X = random.randint(int(CANVAS_WIDTH / 10), int(8 * CANVAS_WIDTH / 10))
        self.Y = random.randint(int(CANVAS_HEIGHT / 10), int(8 * CANVAS_HEIGHT / 10))
        canvas.moveto(self.name, self.X, self.Y)
