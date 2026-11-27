import random
import turtle

screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("#16071c")
screen.title("Draw a flower with Python")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def stars():
    t.penup()
    for _ in range(70):
        x = random.randint(-390, 390)
        y = random.randint(-230, 230)
        t.goto(x, y)
        t.dot(random.randint(2, 4), "white")

def stem():
    t.penup()
    t.goto(0, 60)
    t.setheading(-72)
    t.color("#2e9e5b")
    t.pensize(7)
    t.pendown()
    t.forward(210)
    t.penup()
    t.goto(-12, -85)
    t.setheading(165)
    t.fillcolor("#2e9e5b")
    t.begin_fill()
    t.pendown()
    t.circle(55, 75)
    t.left(105)
    t.circle(55, 75)
    t.end_fill()
def petal(fill_color, border_color, scale=1.0):
    t.color(border_color, fill_color)
    t.pensize(2)
    t.begin_fill()
    t.pendown()
    t.circle(95 * scale, 55)
    t.left(125)
    t.circle(95 * scale, 55)
    t.left(125)
    t.end_fill()

def flower():
    # طبقة البتلات الخارجية
    for _ in range(8):
        t.penup()
        t.goto(0, 60)
        t.setheading(t.heading() + 45)
        petal("#a81c5a", "#f28cb3", scale=1.0)
    for _ in range(8):
        t.penup()
        t.goto(0, 60)
        t.setheading(t.heading() + 45 + 22.5)
        petal("#d62b70", "#f9b4cf", scale=0.72)

# مركز الوردة
    t.penup()
    t.goto(0, 48)
    t.color("#ffd166", "#f77f00")
    t.begin_fill()
    t.pendown()
    t.circle(12)
    t.end_fill()
stars()
stem()
flower()

screen.exitonclick()  # إ