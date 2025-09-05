import turtle

# Create a turtle screen and set up
screen = turtle.Screen()
screen.bgcolor("black")

# Create a turtle object
my_turtle = turtle.Turtle()
my_turtle.color("cyan")
my_turtle.pensize(3)
my_turtle.speed(2)

# Draw a square
for _ in range(4):
    my_turtle.forward(100)   # Move forward 100 units
    my_turtle.right(90)      # Turn right 90 degrees

# Keep the window open
screen.mainloop()

screen=turtle.Screen()

turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)