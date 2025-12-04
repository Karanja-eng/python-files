import random, sys

JAPANESE_NUMBERS = {1: 'ICHI', 2: 'NI', 3: 'SAN', 4: 'SHI', 5:'GO', 6: 'ROKU'}

print("""in this traditional japanese game two dice are rolled in a bamboo cup by the dealer 
      sitting on the floor. 
      The player must guess if the dice total to an even or odd(han) number.""")

purse = 5000

while True:
    #place your bet
    print('You have', purse, 'mon how much do you bet? (or QUIT)')
    while True:
        pot = input('> ')
        if pot.upper() == 'QUIT':
            print('Thanks for playing!')
            sys.exit()
        elif not pot.isdecimal():
            print("please enter a number.")
        elif int(pot) > purse:
            print("you do not have enough to make the bet.")
        else:
            #This is a vald bet
            pot = int(pot) #convert pot to integer
            break #exit the loop once a valid bet is plced
     #Roll the dice

    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)

    print("the player swirls the cup and you hear the rattling of the dice")
    print("the player slams the cup on the floor ,still covering the dice and asks for your bet")
    print()
    print('  CHO(even) or HAN(odd)?')

    #let  the player bet cho or han
    while True:
        bet = input('> ').upper()
        if bet != 'CHO' and bet != 'HAN':
            print('please enter either CHO or HAN ')
            continue
        else:
            break

    #reveal the dice results
    print("the dealer lifts he cup ro release")
    print(' ', JAPANESE_NUMBERS[dice1], '-', JAPANESE_NUMBERS[dice2])
    print('   ',dice1, '-', dice2)

   # Determie if the player won
    rollseven = (dice1 + dice2)% 2 == 0 
    if rollseven:
        correctBet = 'CHO'

    else:
        correctBet='HAN'
    playerWon = bet = correctBet
    #Display the bet results
    if playerWon:
        print('you won! you take', pot ,'mon.')
        purse = purse + pot #add the pot from players purse
        print('The house collects a', pot//10, 'mon fee.')
        purse = purse - (pot//10) #The house fee is 10%

    else:
        purse = purse -pot   #subtract the purse from players pot
        print('you lost')

    #check if player has run out of money
    if purse == 0:
        print("you have run out of money")
        print("Thanks for playing")
        sys.exit()

