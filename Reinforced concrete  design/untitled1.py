# -*- coding: utf-8 -*-
"""
Created on Sat Aug 31 21:06:22 2024

@author: HP
"""


import turtle

wn =turtle.Screen()
wn.title("structural drawing")

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("provide , align="center", font=("courier",24,'normal'))

def draw_footing():
    turtle.forward(100)
    turtle.right(-90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(50)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(-90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(35)
    turtle.right(90)
    turtle.forward(250)
    turtle.right(90)
    turtle.forward(35)
    
def draw_main():
    turtle.forward(-10)
    turtle.right(-90)
    turtle.forward(230)
    turtle.right(90)
    turtle.forward(10)
    

def draw_square(side):
    turtle.forward(side)
    turtle.right(90)
    turtle.forward(side)
    turtle.right(90)
    turtle.forward(side)
    turtle.right(90)
    turtle.forward(side)
def draw_line(length):
    turtle.forward(length)
def draw_line2(length):
    turtle.right(90)
    turtle.forward(length)
def draw_arrow():
    turtle.forward(10)
def draw_circle(diameter):
    turtle.fillcolor('black')
    turtle.begin_fill()
    turtle.circle(diameter)
    turtle.end_fill()  
def pen(x,y):
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()
    
pen(-100,190)
draw_footing()  
pen(138,170)
draw_main() 
pen(-100, -200)
draw_square(250)
pen(45, -95)
draw_square(50)
pen(120, 40)
draw_line(230)
pen(140, -160)
draw_line2(230)
pen(145, 10)
draw_line(240)
pen(-60, -195)
draw_line2(240)
pen(145, 5)
draw_line(10)
pen(-65, -195)
draw_line2(10)
pen(-65, 45)
draw_line(10)
pen(-95,15)
draw_line2(10)
pen(300,-80)

pen(125, 165)
draw_circle(5)
x = 125
y= 165
bars = 0
while bars  < 5:
    x = x-40
    pen(x  ,y)
    draw_circle(5)
    bars = bars + 1
pen(300,-300) 