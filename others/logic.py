import random #code starts by importing the random package
#functions to initialise game/grid at the start

def start_game(): #this function will be used to initialise the game at start of programme
    
    

    mat = []   #an empty list mat is declared 

    for i in range(4): #the for loop iterates through 4 values (i in range (4))
                      #for each value it genrates a new list containing 4 elements ([0]*4)
                      #these lists represent each of the 4 possible positions on the gme/grid
                      #the code appends an empty list#
                      #then appends 4 lists each with 4 elements
                      #the first list has 0 elements the second 1 element the third 2 elements and so on

        mat.append([0] * 4) ##appending 4 list each with four elements as 0
                             #these lists represent the cells on the grid\game
                             #the first list mat[0] represents cell 0 and so on

        
        #printing controls for users
        print("commands are as follows: ")
        print("'W' or 'w' : Move up")
        print("'S' or 's' : Move down")
        print("'A' or 'a' : Move left")
        print("'D' or 'd' : Move right")

    #function to add a new 2 in grid at any random empty cell
    def add_new_2(mat): #this function takes 1 argument mat
                  #mat is a python list object (a data structure that stores multiple items)
                  #the function begins by choosing two random numbers r and c 
                  #it then uses these numbers to specify the row and column number #
                  # at which the new 2 should be inserted ino the grid


        #choosing a random index for row and column
        #the code  declares 2 variables r and c 

        #these will hold the row and column numbers at which the new 2 will be inserted into the grid
        r = random.randint(0, 3)
        c = random.randint(0, 3)
        #while loop will break asthe random cell chosen will be empty(or contains zero)
        while (mat[r] != 0):
             r = random.randint(0, 3)
             c = random.randint(0, 3)

        #we will place a 2 at that empty random cell
        mat[r] = 2

        
        #calling functin to add a new 2 in grid after every step
        add_new_2(mat)
        return mat  #finally it returns mat as its result
        #finally the add_new_2 function is called with the newly selected cell as its argument
    

        #function to get the current state of game
def get_current_state(mat):
    #if any cell contains 2048 we have won

    for i in range (4):  #the code loops through each integer in the mat array
        #it checks to see if the valu stored at the locatio in the mat array matches 2048
        #if it does it returns"YOU WON"
        for j in range(4):
            if(mat[i][j]== 2048):
                return'WON'
    #if at any point during the loop all four cells in mat have a value 0 then the game is not ove
    #and the code will continue to loop through the remaining cells in mat

    
    for i in range(4):
        for j in range(4):
            if(mat[i][j]== 0):
                return'GAME NOT OVER'
#or if no cell is empty now
#but if after any move lft,right,up,down if any two cells get merged and create an empty cell
#then also game is not over

#the code checks to see if two ce;;s have been merged
#if two cells have been merged it returns'GAME NOT OVER'
    for i in range(3):
      for j in range(3):
        if (mat[i][j] == mat[i+ 1][j] or mat[i][j]== mat[i][j + 1]):
            return 'GAME NOT OVER'
   #in case of atie
   # the code will check to see if the cells at the given coordinates are equal
   # if they are it returns 'GAME NOT OVER'
   # if they are not it returns 'LOST'     
    for j in range(3):
        if(mat[3][j]== mat[3][j + 1]):
            return 'GAME NOT OVER!'
        
    #else we have lost the game
    return 'LOST'
#all functions defined below are for left swap initially
#functions to compress the grid after every step before and after merging cells
def compress(mat):
    #the code compresses the grid by copying each cells value to anew list

    #bool function to determine if any change happened or not
    changed =False
    #empty grid
    #the code starts by creating an empty list
    new_mat = []
    #and then it loops through all the cells in the matrix
    #with the ceels empty
    for i in range (4):
        new_mat.append ([0] * 4)
    
    #here we will shift entries of eah cell to its extreme 
    #left row by row
    # # loop to traverse rows
    for i in range (4):
        pos = 0

        #loop to traverse each column in respective row
        for j in range(4):
            if(mat[i][j] != 0):

                #if celli is not empty then we will shift its number to 
                #previously empty cell in that row
                #denoted by os varriable
                new_mat[i][pos] = mat[i][j]

                if(j != pos ):
                    changed = True
                pos += 1
    #returning new compressed matrix and the flag variable
    return new_mat, changed

#function to merge the cells in matrix after compressing
def merge(mat):

    changed =False
    for i in range (4):
        for j in range(3):
            #if current cell has same vlue as next cell in the row
            #and they are not empty then
            if (mat[i][j] == mat[i][j + 1]and mat[i][j] != 0):
                #double the current cell value and empty the next cell
                mat[i][j] = mat[i][j] *2
                mat[i][j + 1] = 0
                #make bool variable True indicatingthe new grid after marging is different
                changed = True
    return mat, changed

#function to reverse the matrix
#means reversing the content of each row
def reverse(mat):
    new_mat = []
    for i in range (4):
        new_mat.append([])
        for j in range(4):
            new_mat[i].append(mat[i][3 - j])
    return new_mat
#function to get the transpose of matrix means interchanging rows and columns
def transpose(mat):
    new_mat = []
    for i in range(4):
        new_mat.append([])
        for j in range(4):
            new_mat[i].append(mat[j][i])
        return new_mat
#function to update the matrix
#if we move / swipe left
def move_left(grid):

    #first compress the grid
    new_grid,changed1 = compress(grid)

    # then merge the cells.
    new_grid, changed2 = merge(new_grid)

    changed = changed1 or changed2

    #again compress after marging
    new_grid, temp = compress(new_grid)

    #return new matrix and bool changed
    #telling whwther the grid is same or different
    return new_grid, changed 
#function to update the matrix
#if we move / swipe left
def move_right(grid):

    #to move right we just reverse the matrix
    new_grid = reverse(grid)

    #then move left
    new_grid, changed = move_left(new_grid)

    #then again reverse matrix will give us desired result
    new_grid = reverse(new_grid)
    return new_grid, changed 

#function to update matrix
#if we move  / swipe up
def move_up(grid):

    #to move up we just take transpose of matrix
    new_grid = transpose(grid)
    
    #then move left(calling all included functions) then
    new_grid, changed = move_left(new_grid)
    #again take transpose will give the desired results

    new_grid = transpose (new_grid)
    return new_grid, changed

#function to update the matrix
#if we move /swipe down
def move_down(grid):
    #to move down we take transpose
    new_grid = transpose(grid)

    new_grid, changed = move_left(new_grid)

    #move right and then again
    new_grid = transpose(new_grid)
    return new_grid, changed

#this file only contains all the logic
#functions to be called in main function
#present in the other file

            
