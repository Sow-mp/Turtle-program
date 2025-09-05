import turtle

# Create turtle screen and turtle object
screen = turtle.Screen()
t = turtle.Turtle()

# Optional: Customize turtle appearance
t.pensize(2)
t.color("blue")
screen.bgcolor("red")
# Draw a square (4 sides)
for _ in range(4):
    t.forward(100)   # Move forward by 100 units
    t.right(90)      # Turn right 90 degrees

turtle.reset()
turtle.shape("circle")
turtle.shapesize(5,2)
turtle.tilt(45)
turtle.tiltangle()

# Keep window open until clicked
screen.exitonclick()

