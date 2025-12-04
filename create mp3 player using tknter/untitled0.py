# -*- coding: utf-8 -*-
"""
Created on Fri Aug 30 17:11:02 2024

@author: HP
"""
import turtle  

def draw_rectangle(width, height, color):  
    turtle.fillcolor(color)  
    turtle.begin_fill()  
    for _ in range(2):  
        turtle.forward(width)  
        turtle.right(90)  
        turend_filltle.forward(height)  
        turtle.right(90)  
    turtle.()  

def draw_beam(width, height):  
    turtle.penup()  
    turtle.goto(-width/2, height/2)  
    turtle.pendown()  
    draw_rectangle(width, height, 'gray')  # Beam color  

def draw_column(width, height):  
    turtle.penup()  
    turtle.goto(-width/2, height/2)  
    turtle.pendown()  
    draw_rectangle(width, height, 'blue')  # Column color  

def draw_slab(width, height):  
    turtle.penup()  
    turtle.goto(-width/2, height/2)  
    turtle.pendown()  
    draw_rectangle(width, height, 'green')  # Slab color  

def draw_pad_foundation(width, height):  
    turtle.penup()  
    turtle.goto(-width/2, height/2)  
    turtle.pendown()  
    draw_rectangle(width, height, 'brown')  # Foundation color  

def draw_retaining_wall(width, height):  
    turtle.penup()  
    turtle.goto(-width/2, height/2)  
    turtle.pendown()  
    draw_rectangle(width, height, 'darkgray')  # Retaining wall color  

def main():  
    turtle.speed(1)  

    # Dimensions (you can change these values)  
    beam_width = 60  
    beam_height = 10  
    column_width = 20  
    column_height = 80  
    slab_width = 80  
    slab_height = 15  
    pad_width = 40  
    pad_height = 40  
    wall_width = 30  
    wall_height = 100  

    # Drawing specific elements  
    # Beam  
    draw_beam(beam_width, beam_height)  
    turtle.goto(150, 0)  # Move to a new position  

    # Column  
    draw_column(column_width, column_height)  
    turtle.goto(150, -120)  # Move to a new position  

    # Slab  
    draw_slab(slab_width, slab_height)  
    turtle.goto(300, 0)  # Move to a new position  

    # Pad Foundation  
    draw_pad_foundation(pad_width, pad_height)  
    turtle.goto(300, -80)  # Move to a new position  

    # Retaining Wall  
    draw_retaining_wall(wall_width, wall_height)  
    turtle.goto(500, 0)  # Move to a new position  

    turtle.done()  

if __name__ == "__main__":  
    main()  