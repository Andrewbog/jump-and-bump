from tkinter import Canvas, Tk, CENTER, YES

CANVAS_WIDTH, CANVAS_HEIGHT = 600, 600
MOUSE_X, MOUSE_Y = 300, 300
dt = 1 / 30
weight = 10 ** 1

root = Tk()
root.geometry('1000x1000')
root.title("gravity test")

canvas = Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, background='white')
canvas.pack(anchor=CENTER, expand=YES)


def distance(x1, y1, x2, y2):
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


def mouse_update(event):
    global MOUSE_X, MOUSE_Y
    MOUSE_X = event.x
    MOUSE_Y = event.y


canvas.bind("<Motion>", mouse_update)
