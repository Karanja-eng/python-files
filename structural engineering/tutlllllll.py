

import turtle


def draw_line(length):
    turtle.forward(length)
def draw_line_d(length):
    turtle.right(90)
    turtle.forward(length)
def pen(x,y):
         turtle.penup()
         turtle.goto(x,y)
         turtle.pendown()
def draw_plan_horiz():
    pen(-380,280)
    draw_line(700)
    pen(-380,260)
    draw_line(700)
    pen(-380,40)
    draw_line(700)
    pen(-380,20)
    draw_line(700)
def draw_plan_vert():
    pen(-300,310)
    draw_line_d(350)
    pen(-280,310)
    draw_line(350)
    pen(120,310)
    draw_line(350)
    pen(140,310)
    draw_line(350)

def draw_bar_horiz():
    pen(280,250)
    draw_line_d(250)
    pen(-170,250)
    draw_line(250)
    pen(280,50)
    draw_line(250)
    pen(-170,50)
    draw_line(250)
    pen(140,150)
    draw_line(440)
    
def draw_bar_vert():
    pen(-290,310)
    draw_line_d(250)
    pen(-290,-90)
    draw_line(350)
    pen(110,310)
    draw_line(350)
    pen(110,-90)
    draw_line(350)  

draw_plan_horiz()
draw_plan_vert()
draw_bar_horiz()

pen(300,-300)