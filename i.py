import turtle


screen = turtle.Screen()
t = turtle.Turtle()

def draw_triangle(size):
    for _ in range(3):
        t.forward(size)
        t.left(120)

def draw_square(size):
    for _ in range(4):
        t.forward(size)
        t.left(90)


t.penup()
t.goto(-150, 0)
t.pendown()
draw_triangle(100)


t.penup()
t.goto(0, 0)
t.pendown()
draw_square(100)


t.penup()
t.goto(150, 0)
t.pendown()
t.circle(50)

screen.exitonclick()
