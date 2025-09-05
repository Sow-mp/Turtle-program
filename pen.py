import turtle
import turtle

tip = turtle.Turtle()
tip.fillcolor("brown")
tip.begin_fill()

tip.forward(100)     # Draws a line
tip.penup()          # Lifts the pen
tip.goto(0, 100)     # Moves without drawing
tip.pendown()        # Puts the pen down again
tip.forward(100)
tip.dot(80,"red")
tip.exitonclick()
# Draws another line
#tip.fillcolor("brown")


