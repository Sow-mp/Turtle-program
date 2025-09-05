import turtle
for steps in range(100):
    for c in ('blue', 'red', 'green'):
        turtle.color(c)
        turtle.forward(steps)
        turtle.right(30)


turtle.position()

turtle.color("blue")
astamp = turtle.stamp()
turtle.fd(50)
turtle.position()

turtle.clearstamp(astamp)
turtle.position()