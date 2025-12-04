import random

print("Winning rules of the game ROCK PAPER SCISSORS are :\n"
      + "Rock vs Paper -> paper wins\n"
      + "Rock vs Scissors -> Rock wins\n"
      + "Paper vs Scissors -> scissors wins \n")

while True:
    print("enter your choice \n 1 - Rock \n 2 - paper \n 3 - Scissors \n")

    #take the input from user
    choice = int(input("Enter your choice :"))
    #OR the short circuit operator
    #if any of the conditions is true  then it returns True value
    
    #looping untill the user enter invalid input
    while choice >3 or choice <1 :
        choice = int(input('Enter a valid choice please '))

        #initializing value of choice variable
    #corresponding to the choice value
    if choice == 1:
        choice_name = 'Rok'
    elif choice ==2 :
        choice_name = 'Paper'
    else:
        choice_name == 'Scissors'

        #print user choice
    print('User choice is \n', choice_name)
    print('Now its computers turn....')

    #computer chooses randomly any number among (1 , 2 , 3)
    #using randit method of random module
    comp_choice = random.randint(1,3)
    #looping untill comp_choice value is equal to the choice value
    while comp_choice == choice :
        comp_choice = random.randint(1,3)

    #initialises the value of comp_choice_name
    #variable corresponding to the choice value
    if comp_choice == 1:
        comp_choice_name = 'RocK'
    elif comp_choice == 2:
        comp_choice_name = "PapeR"
    else:
        comp_choice_name = 'ScissorS'
    print("Computer choice is \n", comp_choice_name)
    print(choice_name, 'Vs', comp_choice_name)
    #checking for a draw
    if choice == comp_choice:
        print('Its a draw.', end="")
        result="DRAW"
    #condition for winning
    if (choice ==1 and comp_choice ==2):
        print('paper wins =>' ,end="")
        result ='PapeR'
    elif (choice==2 and comp_choice ==1):
        print('paper wins =>' ,end="")
        result='Paper'

    if (choice ==1 and comp_choice ==3):
        print('Rock wins =>' ,end="")
        result ='Rock'
    elif (choice==3 and comp_choice ==1):
        print('Rock wins =>' ,end="")
        result='RocK'
    
    if (choice ==2 and comp_choice ==3):
        print('Scissors wins =>' ,end="")
        result ='ScissorS'
    elif (choice==3 and comp_choice ==2):
        print('Scissors wins =>' ,end="")
        result='Rock'
    
    #printing either user or computer wins or draw
    if result == 'Draw':
        print("<== Its a tie")
    if result == choice_name:
        print("<== User wins ==>")
    else:
        print("<== computer wins ==>")
    print("Do you want to play again? (Y/N)")
    #if user input is n or N then condition is true
    ans = input().lower
    if ans == 'n':
        break
#after coming out of the while loop
#we print thanks for playing
print("thanks for playing")







