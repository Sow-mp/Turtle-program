# importing turtle module
import turtle

# number of side
sides = 5

# size
n = 10

# creating instance of turtle
pen = turtle.Turtle()

# loop to draw a side
for i in range(n * sides):
    # drawing side of
    # length i*10
    pen.forward(i * 10)

    # changing direction of pen
    # by 360/sides degree in clockwise
    pen.right(360 / sides)

# closing the instance
turtle.done()#Keeps the window open

import turtle

screen = turtle.Screen()

# background color
screen.bgcolor("lightpink")

# turtle object
y = turtle.Turtle()


# define function
# for drawing rays of Sun
def drawFourRays(t, length, radius):
    for i in range(4):
        t.penup()
        t.forward(radius)
        t.pendown()
        t.forward(length)
        t.penup()
        t.backward(length + radius)
        t.left(90)


# Draw circle
# to make sun
y.penup()
y.goto(85, 110)
y.fillcolor("yellow")
y.pendown()
y.begin_fill()
y.circle(45)
y.end_fill()

# Use the defined
# function to draw rays
y.penup()
y.goto(85, 169)
y.pendown()
drawFourRays(y, 85, 54)
y.right(45)
drawFourRays(y, 85, 54)
y.left(45)

# To keep the
# output window active
turtle.done()