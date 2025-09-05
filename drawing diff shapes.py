import turtle as t


#sides=int(input("enter the sides"))

#angle=360/sides
def draw_shapes(num):
    ang=360/num
    for i in range(num):
       t.forward(50)
       t.right(ang)
       t.forward(50)

for i in range(3,11):
    draw_shapes(i)
