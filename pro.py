for i in range(1, 6):
 if i % 2 == 0:
     continue
 if i == 5:
     break
 print(i, end=" ")

x = [1, 2, 3]
print(x == x[::-1])

#x = True + True + [1]
#print(x)
import turtle

a = list(range(10))
print(a[2:8:3])
for steps in range(100):
    for c in ('blue', 'red', 'green'):
        turtle.color(c)
        turtle.forward(steps)
        turtle.right(30)