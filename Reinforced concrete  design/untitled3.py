# -*- coding: utf-8 -*-
"""
Created on Mon Sep  2 10:54:04 2024

@author: HP
"""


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
    pen(230,250)
    draw_line_d(200)
    pen(-170,250)
    draw_line(200)
    pen(230,50)
    draw_line(200)
    pen(-170,50)
    draw_line(200)
    pen(140,150)
    draw_line(440)
    
def draw_bar_vert():
    pen(-270,-40)
    draw_line_d(150)
    pen(-270,180)
    draw_line(150)
    pen(110,-40)
    draw_line(150)
    pen(110,180)
    draw_line(150)  
    pen(-80,20)
    draw_line(260)

draw_plan_horiz()
draw_plan_vert()
draw_bar_horiz()
draw_bar_vert()

def draw_cross():
    turtle.right(90)
    turtle.forward(70)
    turtle.right(90)
    turtle.forward(75)
    turtle.right(-90)
    turtle.forward(50)
    turtle.right(-90)
    turtle.forward(75)
    turtle.right(90)
    turtle.forward(110)
    turtle.right(90)
    turtle.forward(75)
    turtle.right(-90)
    turtle.forward(50)
    turtle.right(-90)
    turtle.forward(75)
    turtle.right(90)
    turtle.forward(80)
    
pen(-380,-200) 
draw_cross()  
pen(20,-200)
turtle.right(-90)
draw_cross() 
pen(-380,-150) 
draw_line(360)
pen(20,-150) 
draw_line(360)

pen(-380,-160) 
draw_line(155)
pen(-180,-160) 
draw_line(155)
pen(20,-160) 
draw_line(155)
pen(210,-160) 
draw_line(155)

pen(-310,-190) 
draw_line(210)

pen(90,-190) 
draw_line(210)
def draw_circle(diameter):
    turtle.fillcolor('black')
    turtle.begin_fill()
    turtle.circle(diameter)
    turtle.end_fill()  

def draw_bars(x,y,number,space):
    bars = 0
    while bars  < number:
        x = x - space
        pen(x  ,y)
        draw_circle(2)
        bars = bars + 1
   
draw_bars(402,-165,5,38)
draw_bars(190,-165,4,38)
draw_bars(-10,-165,4,38)
draw_bars(-210,-165,4,38)
draw_bars(340,-188,6,42)
draw_bars(-80,-188,5,42)

pen(300,-300)
