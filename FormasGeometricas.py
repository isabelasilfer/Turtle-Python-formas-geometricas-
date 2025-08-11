import turtle
t = turtle.Turtle()
t.color('pink')
t.width(6)

for i in range (4):
    t.forward(100)
    t.right(90)

t.penup()
t.backward(250)
t.pendown()

t.color('purple')
t.width(6)
t.forward(120)
t.left(120)
t.forward(120)
t.left(120)
t.forward(120)

t.penup()
t.forward(220)
t.pendown()

t.color ('red')
t.width(6)
t.circle(60)

t.penup()
t.backward(620)
t.pendown()
t.penup()
t.left(100)
t.pendown()
t.penup()
t.forward(100)
t.pendown()

t.color ('blue')
t.width(6)
for i in range (6):
    t.forward(100)
    t.right(60)

turtle.done()
