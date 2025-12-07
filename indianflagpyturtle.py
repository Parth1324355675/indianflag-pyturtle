import turtle

screen = turtle.Screen()
screen.title("Indian Flag")
screen.setup(width=900, height=700)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)

# flag geometry
flag_w = 400
stripe_h = 67
top_x = -200
top_y = 100

def draw_filled_rect(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)          # ensure it's facing right
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()
    t.penup()

# Draw top saffron stripe
draw_filled_rect(top_x, top_y, flag_w, stripe_h, "orange")

# Draw middle white stripe (white fill is not visible, but we draw white rect to keep alignment)
draw_filled_rect(top_x, top_y - stripe_h, flag_w, stripe_h, "white")

# Draw bottom green stripe
draw_filled_rect(top_x, top_y - 2*stripe_h, flag_w, stripe_h, "green")

# Draw a black outline around the full flag
t.goto(top_x, top_y)
t.setheading(0)
t.pendown()
t.color("black")
for _ in range(2):
    t.forward(flag_w)
    t.right(90)
    t.forward(3*stripe_h)
    t.right(90)
t.penup()

# Draw Ashoka Chakra at center of middle stripe
chakra_radius = 33
center_x = top_x + flag_w/2
center_y = top_y - stripe_h - (stripe_h/2)  # center of middle stripe
t.goto(center_x, center_y - chakra_radius)
t.setheading(0)
t.pendown()
t.color("navy")
t.pensize(2)
t.circle(chakra_radius)

# 24 spokes
for i in range(24):
    t.penup()
    t.goto(center_x, center_y)
    t.setheading(90 + i * (360/24))  # start from top and rotate
    t.pendown()
    t.forward(chakra_radius)
    t.backward(chakra_radius)

t.penup()
turtle.done()
