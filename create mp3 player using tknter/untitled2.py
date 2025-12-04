# -*- coding: utf-8 -*-
"""
Created on Fri Aug 30 17:44:06 2024

@author: HP
"""

import turtle

# Function to draw a beam
def draw_beam():
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)

# Function to draw a slab
def draw_slab():
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(100)
    turtle.right(90)

# Function to draw a column
def draw_column():
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)

# Function to draw a foundation
def draw_foundation():
    turtle.circle(50)

# Main code
turtle.speed(1)

# Drawing beam
turtle.penup()
turtle.goto(-200, 0)
turtle.pendown()
draw_beam()

# Drawing slab
turtle.penup()
turtle.goto(-200, -50)
turtle.pendown()
draw_slab()

# Drawing column
turtle.penup()
turtle.goto(-150, 0)
turtle.pendown()
draw_column()

# Drawing foundation
turtle.penup()
turtle.goto(0, -50)
turtle.pendown()
draw_foundation()

turtle.done()