#this is a game that progresses by counting 1 to 21 with the player who calls 21 being eliminated

#returns the nearest multiple to 3
def nearestMultiple (num):
    if num >= 4:    #if num is greater than or equal to 4 
       near = num + (4 - (num % 4))  #calculates  nearest multiple of 4 and stores it in near
    else :
        near = 4
    return near

def lose1():
    print("\n\nYou lose!")
    print("Better luck next time!")
    exit(0)

#check whether the numbers are consecutive
def check(xyz):
    i = 1 #i is set to 1 and it'll start counting from 0
    while i < len(xyz): #while i is less than length of xyz
         #len function will determine how many numbers are in xyz
        if (xyz[i]-xyz[i-1]) != 1:
            return False
        i = i +1
        return True

#starts the game 
def start1():  #starts th game by assigning xyz  a new length 0
    xyz = []      #code creates an empty list xyz
    last = 0   #  causes last to always return 0 because there are no numbers yet in xyz
               #last in particular will keep track of players score

    while True:   #while loop is created which will run untill player passes CTRL + C
                #this while loop is ressponsible for playing the game
        print("Enter 'F to take the first chance.")
        print("Enter 'S' to take the second chance.")
        chance = input('> ')

        #player takes the first chance 
        if chance == 'F':
            while True:
                if last == 20:
                    lose1()
                else :
                    print("nYour turn,")
                    print("How many numbers do you wish to enter")
                    inp = int(input('> '))
                    if inp > 0 and inp <+ 3 :#if player inputs a number greater than 0 and less than 3 
                                             #programme calculates theire chances of winning as 4-input()
                        comp = 4 - inp
                    else :
                        print ("wrong input . You ae disqualified from the game")
                        lose1()
                    i , j = 1, 1
                    print("Now enter the values")
                    while i <= inp:
                        a = input('> ')
                        a = int(a)
                        xyz.append(a)
                        i = i + 1

                    #stores the last element of xyz
                    last = xyz[-1]

                    #checks whether the input numbers are consecutive
                    if check(xyz) == True: #check function is called to check if each number in xyz is consecutive
                        if last == 21:
                            lose1()

                        else :
                            #computers turn
                            while j <= comp:
                                xyz.append (last + j)
                                j = j +1
                                print("order of input after computer's turn is")
                                print(xyz)
                                last = xyz(-1)
                    else :
                        print("\nYou didi not input consecutive integers")
                        lose1()

        #player takes the second chance
        elif chance == 'S':
            comp = 1
            last = 0
            while last < 20:
                #computer's turn
                j = 1
                while j <= comp:
                    xyz.append(last + j)
                    j = j + 1
                print ('Order of inputs after computers turn is :')
                print (xyz)
                if xyz[-1] == 20:
                    lose1()


                else:
                    print ("\n Your turn.")
                    print ("\nHow many numbers do you wish to enter")
                    inp =input('> ')
                    inp = int(inp)
                    i = 1
                    print("Enter your values")
                    while i <= inp:
                        xyz.append(int(input('> ')))
                        i = i +1
                    last = xyz[-1]
                    if check(xyz) == True:
                        #print (xyz)
                        near = nearestMultiple(last)
                        comp = near - last 
                        if comp == 4:
                            comp= 3
                        else:
                            comp = comp
                    else:
                        #if inputs are not consecutive
                        #automatically disqualified
                        print("\nYou did not input consecutive integers")
                        #print("you are disqualified from the game")
                        lose1()
            print("\nCONGRATULATIONS!!!")
            print("YOU WIN") 
            exit(0)
        else:
            print("wrong choice")

game = True
while game == True:
    print("player 2 is computer.")
    print("Do you want to play the 21 number game")
    ans = input('> ')
    if ans == 'yes' :
        start1()
    else :
        print("Do you want to quite the game?(Yes / No)")
        nex = input('> ')
        if nex == "Yes":
            print("You are quitting the game")
            exit(0)
        elif nex == "No":
            print("continuing.....")
        else:
            print("wrong choice")

        



                        
