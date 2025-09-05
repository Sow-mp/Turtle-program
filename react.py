import turtle



def drawrectangle(t,width,height,color):
    t.fillcolor(color)
    t.begin_fill()
    t.forward(width)
    t.left(90)
    t.forward(width)
    t.left(90)
    t.forward(width)
    t.left(90)
    t.forward(width)
    t.left(90)
    t.end_fill()


screen=turtle.Screen()
screen.bgcolor("white")
tip=turtle.Turtle()
tip.shape("turtle")
tip.color("red")
tip.speed(2)

tip.penup()
tip.goto(100, -130)
tip.pendown()
drawrectangle(tip, 20, 90, "brown")
tip.penup()
tip.goto(100, -130)
tip.pendown()
drawrectangle(tip, 20, 90, "brown")
tip.exitonclick()



