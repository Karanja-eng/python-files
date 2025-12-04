import random

name = input("what is your name?")
print("Good luck!", name)

words = ['rainbow','computer','science','programming',
         'python','mathematics','player','condition',
         'reverse','water','board','geeks']

word = random.choice(words)

print("guess the characters")

guesses = ''
#any number of turns can be used here 
turns = 12
while turns > 0:

    #counts the number of times the user fails
    failed = 0
    
    #all characters from the input 
    #word taking one at a time
    for char in word:
        #comparing the characters with the characters in guesses
        if char in guesses:
            print(char,end=" ")

        else :
            print("_")

            #for every failue 1 will be increamented in failure
            failed += 1

    if failed == 0:
        #user will win the game if failes == 0
        #"you win" will be given in output
        print("you win")

        #this prints the correct word
        print("The word is: " , word)
        break
    #if the user inputs the wrong alphabet then
    #it will ask user to input another alphabet

    print()
    guess = input("guess a character:")

    #every input character will be stored in guesses
    guesses += guess
    #check input with the characters in word
    if guess not in word:
        turns -= 1

        #if the characters dont match the word
        #'wrong' will be given as output

        print('wrong')
        #this will print the number of turns left for this user
        print("you have", + turns, "more guesses")

        if turns == 0:
            print ("you loose")

 