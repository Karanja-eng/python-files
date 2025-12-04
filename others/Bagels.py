"""Bagels 
a  deductive game where you must guess a number based on clues"""

import random
NUM_DIGITS = 3 #(!) try setting this to 1 or 10
MAX_GUESSES = 10 #(!) TRY SETTING this to 10 or 100

def getSecretNum():
    #returns a string made up of NUM_DIGITS unique random digits.
    numbers = list ('0123456789') #create  a list of digits from 0 t0 9
    random.shuffle(numbers)  #shuffle them into random order.

    #get the first NUM_DIGITS digits in the list for the secret number:

    secretNum = ""
    for i in range (NUM_DIGITS):
        secretNum += str(numbers[i])
    return secretNum

def getClues(guess, secretNum):
    #returns a string with the pico,fermi,bagels cluess for a guess and secret number pair
    if guess == secretNum:
        return 'You got it'
    
    clues = []

    for i in range (len(guess)):
        if guess[i] == secretNum[i]:
            #A correct digit is in the correct place
            clues.append('Fermi')
        elif guess [i] in secretNum:
            #A correct digit is in the wrong place
            clues.append('pico')
    if len(clues) == 0:
        return 'Bagels'  #there are no correct digits at all
    else:
        #sort the clues into alphabetical order so their original order doesnt give information away
        clues.sort()
        #make a single string from the list of string clues
        return '' .join(clues)
    


def main():
    print('''Bagels a deductive logic game.
          By Karanja
          i am thinking of a{}-digit number with no repeated digits.
          Try to guess what it is.Here are some clues:
          when i say :     That means
          pico              one digit is correct but in the wrong position.
          Fermi             One digit is correct and in the right position.
          Bagels            No digit is correct

        For example, if the secret number was 248, and your guess was 843, the clues would be Fermi pico.
          '''.format(NUM_DIGITS))
    
    while True:   #main game loop
        #this stores the secret number the player needs to guess:
        secretNum = getSecretNum()
        print("i have thought up a number.")
        print("you have {} guesses to get it.".format(MAX_GUESSES))

        numGuesses = 1
        while numGuesses <= MAX_GUESSES:
            guess = ''
            #keep looping untill they enter a valid guess:
            while len(guess) != NUM_DIGITS or not guess.isdecimal():
                print('Guess #{}: '.format(numGuesses))
                guess = input('> ')

            clues = getClues(guess, secretNum)
            print(clues)
            numGuesses += 1

            if guess == secretNum:
                break  #They're correct hence break from this loop
            if numGuesses > MAX_GUESSES:
                print('you ran out of guesses.')
                print('The answer was{}.'.format(secretNum))
    
        #ask players if they want to play again
        print('Do you want to play again? (yes/no)')
        if not input('> ').lower().startswith('y'):
            break
    print('thanks for playing')

#if the programm is run( instead of imported ), run the game:
if __name__== '__main__':
    main()            
            
