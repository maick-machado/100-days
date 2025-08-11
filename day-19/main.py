from turtle import Turtle, Screen

screen = Screen()
pepe = Turtle()

def w():
    pepe.forward(10)

def a():
    pepe.left(90)

def d():
    pepe.right(90)

def s():
    pepe.right(180)

screen.listen()
screen.onkey(w,"w")
screen.onkey(a,"a")
screen.onkey(d,"d")
screen.onkey(s,"s")

screen.exitonclick()