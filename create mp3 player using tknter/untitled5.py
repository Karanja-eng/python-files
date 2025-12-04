# -*- coding: utf-8 -*-
"""
Created on Fri Aug 30 19:12:28 2024

@author: HP
"""

# -*- coding: utf-8 -*-
"""
Created on Fri Aug 30 17:56:18 2024

@author: HP
"""

import turtle  

def draw_rectangle(width, height, color):  
    turtle.fillcolor(color)  
    turtle.begin_fill()  
    for _ in range(2):  
        turtle.forward(width)  
        turtle.right(90)  
        turtle.forward(height)  
        turtle.right(90)  
    turtle.end_fill()  

def draw_circle(diameter,color):
    turtle.fillcolor(color)  
    turtle.begin_fill()
    turtle.circle(diameter)
    turtle.end_fill() 
    
def draw_outer_beam(width, height):    
    turtle.penup()
    turtle.goto(-200, 0)
    turtle.pendown()
    draw_rectangle(width,height,'grey')
    
def draw_inner_beam(width, height):    
    turtle.penup()
    turtle.goto(-180, -20)
    turtle.pendown()
    draw_rectangle(width,height,'white')
    

    
def draw_reinforcement(diameter):
    turtle.pendown()
    turtle.penup()
    
    turtle.goto(-172, -35)    
    draw_circle(diameter,'black')
    turtle.goto(-172, -160)
    draw_circle(diameter,'black')
    turtle.goto(0,0)
    
def main():  
    turtle.speed(3)  

    # Dimensions (you can change these values)  
    beam_width = 180 
    beam_height = 200
    bar_diameter = 8
    draw_outer_beam(beam_width, beam_height)
    #turtle.goto(150, 0)
    draw_inner_beam(beam_width - 40, beam_height - 40)
    #turtle.goto(150, 0)  # Move to a new position  
    draw_reinforcement(bar_diameter)
    turtle.done()  

if __name__ == "__main__":  
    main()  