import turtle
import math

def draw_square(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    for _ in range(4):
        t.forward(size)
        t.left(90)

def draw_tree(t, x, y, size, angle, level):
    if level == 0:
        return
    draw_square(t, x, y, size)
    x_new = x + size * math.cos(math.radians(angle))
    y_new = y + size * math.sin(math.radians(angle))
    draw_tree(t, x_new, y_new, size * 0.7, angle + 30, level - 1)
    draw_tree(t, x_new, y_new, size * 0.7, angle - 30, level - 1)

def main(level=5):
    screen = turtle.Screen()
    screen.bgcolor("white")
    t = turtle.Turtle()
    t.speed(0)
    draw_tree(t, -50, -200, 100, 0, level)
    screen.mainloop()
