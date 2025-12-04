import turtle  

def draw_rectangle(width, height, color):  
    rectangle = turtle.Turtle()
    rectangle.fillcolor(color)  
    rectangle.begin_fill()  
    rectangle.speed(1) 
    for _ in range(2):  
        rectangle.forward(width)  
        rectangle.right(90)  
        rectangle.forward(height)  
        rectangle.right(90)  
    rectangle.end_fill()  

def draw_beam(width, height): 
    beam = turtle.Turtle() 
    beam.penup()  
    beam.goto(-width/2, height/2)  
    beam.pendown()  
    draw_rectangle(width, height, 'gray')  # Beam color  

def draw_column(width, height):  
    column = turtle.Turtle()
    column.penup()  
    column.goto(-width/2, height/2)  
    column.pendown()  
    draw_rectangle(width, height, 'blue')  # Column color  

def draw_slab(width, height):  
    slab = turtle.Turtle()
    slab.penup()  
    slab.goto(-width/2, height/2)  
    slab.pendown()  
    draw_rectangle(width, height, 'green')  # Slab color  

def draw_pad_foundation(width, height): 
    foundation = turtle.Turtle() 
    foundation.penup()  
    foundation.goto(-width/2, height/2)  
    foundation.pendown()  
    draw_rectangle(width, height, 'brown')  # Foundation color  

def draw_retaining_wall(width, height): 
    Rwall = turtle.Turtle() 
    Rwall.penup()  
    Rwall.goto(-width/2, height/2)  
    Rwall.pendown()  
    draw_rectangle(width, height, 'darkgray')  # Retaining wall color  

def main():  
    #turtle.speed(1)  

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