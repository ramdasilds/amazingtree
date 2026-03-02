import turtle

t = turtle.Turtle()   # () lagana zaroori hai
screen = turtle.Screen()

screen.bgcolor('black')
t.pensize(2)
t.color('green')
t.left(90)
t.backward(100)
t.speed(0)
t.shape('turtle')

def tree(i):
    if i < 10:
        return
    else:
        t.forward(i)
        t.color('orange')
        t.circle(2)
        t.color('green')

        t.left(30)
        tree(i - 15)

        t.right(60)
        tree(i - 15)

        t.left(30)
        t.backward(i)

tree(100)
t.penup()
t.goto(10, -200)   
t.color("white")
t.hideturtle()   
t.write("Ramdasilds Patel", align="center", font=("Arial", 45, "bold"))
turtle.done()
