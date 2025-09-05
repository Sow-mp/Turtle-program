import turtle

turtle.heading()

print(turtle.heading())#is used
# in Python's Turtle graphics
# module to get the current heading
# (direction) of the turtle in degrees.
#turtle.bgcolor("black")
turtle.forward(100)
turtle.rt(100)
turtle.forward(100)
turtle.rt(100)

turtle.shape("square")
turtle.shapesize(4,2)
turtle.shearfactor(-0.5)
turtle.shapetransform()

import turtle

# Create turtle screen and turtle object
screen = turtle.Screen()
t = turtle.Turtle()

# Optional: Customize turtle appearance
t.pensize(2)
t.color("blue")

# Draw a square (4 sides)
for _ in range(4):
    t.forward(100)   # Move forward by 100 units
    t.right(90)      # Turn right 90 degrees

# Keep window open until clicked
screen.exitonclick()

turtle.exitonclick()

