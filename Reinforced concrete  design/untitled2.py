# -*- coding: utf-8 -*-
"""
Created on Sat Aug 31 21:14:13 2024

@author: HP
"""


import turtle

def draw_external():
    turtle.forward(750)
    turtle.right(90)
    turtle.forward(200)
    turtle.right(90)
    turtle.forward(75)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(-90)
    turtle.forward(175)
    turtle.right(-90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(75)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(-90)
    turtle.forward(175)
    turtle.right(-90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(75)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(-90)
    turtle.forward(175)

def draw_line(length):
    turtle.forward(length)
def draw_line_d(length):
    turtle.right(-90)
    
    turtle.forward(length)
def pen(x,y):
        turtle.penup()
        turtle.goto(x,y)
        turtle.pendown()
def draw_circle(diameter):
    turtle.fillcolor('black')
    turtle.begin_fill()
    turtle.circle(diameter)
    turtle.end_fill()  
def draw_rein():
    pen(-380,300)
    draw_external()
    pen(350,210)
    draw_line(730)
    pen(360,280)
    draw_line(135)
    pen(170,280)
    draw_line(190)
    pen(-70,280)
    draw_line(190)
    pen(-320,280)
    draw_line(100)
    pen(360,280)
    draw_line_d(70)

def draw_bars(x,y,number,space):
    bars = 0
    while bars  < number:
        x = x - space
        pen(x  ,y)
        draw_circle(5)
        bars = bars + 1
def draw_reei():   
    draw_bars(340,215,4,50)
    draw_bars(70,215,4,50)
    draw_bars(-185,215,4,50)
    draw_bars(300,275,2,35)
    draw_bars(190,275,5,40)
    draw_bars(-40,275,5,40)
    draw_bars(-320,275,2,40)

pen(300,-300)