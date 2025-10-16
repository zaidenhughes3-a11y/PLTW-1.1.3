#   a113_circle_of_circles.py
#   Modify this code to draw a circle of circles
import turtle as trtl

painter = trtl.Turtle()
painter.speed(0)
painter.pensize(5)

x = -250
y = -150

num_floors = 63

for floor in range(num_floors):
  
  if floor %21 == 0:
    x = x + 150
    y = -150
    painter.penup()
    painter.goto(x,y)
    
    if floor % 6 > 2:
     painter.color("blue")
    else:
     painter.color("gray")
     
     y = y + 5
     painter.pendown()
     painter.forward(50)
     
wn = trtl.Screen()
wn.mainloop()
