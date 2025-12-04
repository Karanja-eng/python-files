# -*- coding: utf-8 -*-
"""
Created on Fri Aug 30 17:15:40 2024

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
    
def draw_outer_beam(width, height):  
    turtle.penup()  
    turtle.pendown()    
    turtle.goto(-width/2, height/2)
    draw_rectangle(width, height, 'gray')
    
def draw_inner_beam(width, height):  
    turtle.penup()  
    turtle.pendown()    
    turtle.goto(-width/2, height/2)
    draw_rectangle(width, height, 'white')
def main():  
    turtle.speed(1)  

    # Dimensions (you can change these values)  
    beam_width = 200 
    beam_height = 180
    draw_outer_beam(beam_width, beam_height)
    #turtle.goto(150, 0)
    draw_inner_beam(beam_width - 20, beam_height - 20)
    #turtle.goto(150, 0)  # Move to a new position  
      
    turtle.done()  

if __name__ == "__main__":  
    main()  