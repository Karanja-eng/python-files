from tkinter import *
import random

#initialising width of the screen 
WIDTH = 500   # width of the screen
HEIGHT = 500 #HEIGHT OF THE SCREEN
SPEED = 200     # SPEED OF THE SNAKE
SPACE_SIZE= 20      #SPACE OF THE SCREEN
BODY_SIZE = 2     #BODY LENGTH OF THES SNAKE
SNAKE = 'green' #COLOR OF THE SNAKE
FOOD = '#FFFFFF'    #COLOR OF THE FOOD
BACKGROUND = '#000000'  #COLOR OF THE BACKGROUND

#1->the snake class has a single method __init__ which is a special method that is run when
#an instance of the class is created
#2-> the __init__ method initialises the snake object by setting its body_size attribute 
#to the value
#of the BODY_SIZE constant and creating two empty lists : coordinates and squares 
#3-> it then populates the coordinates list with the BODY-SIZE number of[0,0]elements 
#and uses aloop to create a BODY_SIZE number of rectangles on a canvas object using the 
#create _rectangle method with upper left corner at (x,y) and lower right corner at(x+SPACE_SIZE,
#y + SPACE_SIZE) and with the color being specified by the SNAKE constant
#THE  rectangles are appended to the squares list
###

class Snake:
    def __init__(self):
        self.body_size = BODY_SIZE  #initializing the snake object by setting its body_size attribute to 
        #BODY_SIZE constant and creating two empty lists coordinates and squares
        self.coordinates = []
        self.squares = []
        #it populates the coordinates list with body size number of [0, 0]elements
        for I in range (0, BODY_SIZE):
            self.coordinates.append([0, 0])
        #uses a loop to create BODY_SIZED number of of rectangles on a canvas  object usin y + SPACE_SIZE
        for x, y in self.coordinates:
            square = canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE,
                fill = SNAKE, tags ="snake") #color being specified with the SNAKE constant
            self.squares.append(square) #rrectangles are apended to the squares list 

class Food:
    def __init__(self):
        #generating food anywhere in the game 
        #init method initializes a Food object by generating two random integers x and y
        #using random.randint fuction
        x = random.randint(0, 
            (WIDTH / SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0,
            (HEIGHT / SPACE_SIZE) - 1) * SPACE_SIZE
        #these integers are used to specify the upper left corner of a food object
        #which is represented by an oval on a canvas 
        
        self.coordinates = [x, y]# the coordinates attribute of the 
            #food is set to a list containing x and y
        #giving the shape of the food
         #the oval has an upper right corner at (x,y)
        # and lower right corneer at(x + SPACE_SIZE, y+ SPACE_SIZE)
        canvas.create_oval(x, y, x + SPACE_SIZE,
                           y + SPACE_SIZE, fill = FOOD,
                           tag = 'food') #IS FILLED with the color specified 
                                            #in the food constant

def next_turn(snake,food):
    #function next turn takes two arguments (snake object , food object) 
    #the function starts by raking the x, y coordinates of the head of the snake 
    #checks the position of the snake head 
    x, y = snake.coordinates[0]
    #it then uses if to check the value of the direction variable
    #which is not yet defined in this cell
    #depending on the value of the direction the x, y coordinate is 
    #increamented or decreamented by the value of SPACE_SIZE
    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    snake.coordinates.insert(0, (x,y))
    #the new x,y coordinates are then insertd at the begining of the coordinates 
    #list of the snake object
    square = canvas.create_rectangle(
        x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill = SNAKE)
    # anew rectangle is created on the canvas object at the new coordinates 
    #with upper left corner at (x, y) 
    #lower right corner at (x + SPACE_SIZE, y + SPACE_SIZE)
    #colo specified by snake constant 
    snake.squares.insert(0, square)
    #the rectangle is added to the squares list of the snake object
    

    if x == food.coordinates[0] and y == food.coordinates[1]:
        #function checks if the new snake head is at same coordinates as food
        global score
        score += 1
        #if this is the case the score is increamented 
        label.config(text='points:{}'.format(score))
        #the text of the label object is updatedto show the new score  
        canvas.delete("food")
        #the old food object is deleted from the canvas 
        food = Food()
        #a new food object is created and displayed on the canvas 
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake .squares[-1]
        #if the snake has not reached the food the last element in the 
    #coordinates and squares list of the snake object is removed

    #if collision of the snake happens then game over function is called
    if check_collision(snake):
        #the function calls the check collisions function on the snake object
        #if this function returns True the game over function is called 
        game_over()
        #if check collision function returns false then next turn function is called 
    # after a delayed time specified by the speed constant 
    else:
        window.after(SPEED, next_turn, snake, food)
    
#function to control the direction of the snake 
#the function change direction takes one argument  a string new direction
def change_direction(new_direction):
    #it begins by declaring the direction variable as global so that it 
    #can be modified within the function
    global direction
    
    #it uses an if statement to check the value of the new direction 
    
    if new_direction == 'left':
        if direction != 'right':
            direction = new_direction
    #if new diretion is left the function checks if the 
    #current value of direction is not right
    #if this is the case the value of direction is set to left 
    #similar checks are done to the other possible values of new direction
    elif new_direction == 'right':
        if direction != 'left':
            direction = new_direction
    elif new_direction == 'up':
        if direction != 'down':
            direction = new_direction
    elif new_direction == 'down':
        if direction != 'up':
            direction = new_direction
    #this function prevents the snake from immediately reversing direction 
            #and allows it to change direction only if the new 
            #direction is not the opposite of the current direction

#function to chech snakes collision and position 
def check_collision(snake):
    #taking the coordinates of the snake head
    #function begins by taking x , y coordinata of snake head 
    #which is the first element in the coordinates list of the snake object
    x, y = snake.coordinates[0]
    #the function returns true if the collision occurs 
    if x < 0 or x >= WIDTH:
        return True
    #it then checks if the x coordinates is less than zero or greater than or equal to 
    #the value of the width constant 
    elif y < 0 or y >= HEIGHT:
        return True 
    #if y coordinate is less than 0 or > = value oh height constant 
    #if either of this conditions is true it returns true 
    
    for body_part in snake.coordinates [1:]:
        #function uses a for loop to iterate over the elements of the coordinates list of the snake object
        # starting from the second element snake coordinates [1:]
        #for each element the function checks if the x, y coordinates of the element are 
        #same as the x and y coordinates of the head of the snake
        
        if x == body_part[0] and y == body_part[1]:
            return True
        #if this is the case the function returns True
    return False 
    #if the loop finishes without finding any collision the function returns False
#this functionis used to check foer the collision of the snakes head with the wiindow body or 
#collision of head with any other snakes body part
#if collisio is detected the function returns true if ot it returns false    

def game_over():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2,
                      canvas.winfo_height()/2,
                      font =('consolas', 70),
                      text='GAME OVER',
                      fill= 'red', tag='gameover')

#Giving title to the gaming window
window = Tk()
window.title= ('GFG snake game')

score = 0
direction = 'down'
#display of poits scored in game 
label = Label(window,
             text= 'points:{}'.format(score),
             font=('consolas', 20))
label.pack()
canvas = Canvas(window, bg=BACKGROUND, height=HEIGHT, width=WIDTH)
canvas.pack()
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width/2)- (window_width/2))
y = int((screen_height/2)-(window_height/2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

window.bind('<Left>',
           lambda event: change_direction('left'))
window.bind('<Right>',
           lambda event: change_direction('right'))
window.bind('<Up>',
           lambda event: change_direction('up'))
window.bind('<Down>',
           lambda event: change_direction('down'))

snake = Snake()
food= Food()
next_turn(snake, food)
window.mainloop()