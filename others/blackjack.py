"""Blackjack"""

import random, sys

#set up the constants
HEARTS = chr(9829) #character 9829 is 
DIAMONDS = chr(9830)
SPADES = chr(9824)
CLUBS = chr(9827)

BACKSIDE = 'backside'

def getBet(maxBet):
    """Ask the player how much they want to bet for this round"""
    while True:   #kep asking untill they enter a valid amount
        print("How much do you want to bet? (1-{}, or QUIT)".format(maxBet))
        bet = input('> ').upper().strip()
        if bet == 'QUIT':
            print("Thanks for playing.")
            sys.exit()

        if not bet.isdecimal():
            continue # if the player didnt eter a number, ask again

        bet = int(bet)
        if 1 <= bet <= maxBet:
            return bet #player entered a valid bet

def getDeck():
    """Return a list of (rank,suit) tuples for all 52 cards"""
    deck = []
    for suit in (HEARTS,DIAMONDS,SPADES,CLUBS):
        for rank in range( 2, 11):
            deck.append((str(rank), suit))   #add the numbered cards
        for rank in ('J', 'Q', 'K', 'A'):
            deck.append((rank, suit)) # Add the face and ace cards
    random.shuffle(deck)
    return deck

def displayHands(playerHand, dealerHand,showDealerHand):
    """show the players and dealers cards. Hide the dealers first
    card if showDealerHand is False."""
    print()
    if showDealerHand:
        print('DEALER:', getHandValue(dealerHand))
        displayCards(dealerHand)
    else:
        print('DEALER: ???')
        #hide the dealers first card
        displayCards(playerHand)

def getHandValue(cards):
    """returns the value of cards. Face cards are worth 10, aces are 
    worth 11or 1(this function picks the most suitable ace value)."""
    value = 0
    numberOfAces = 0
    
    #Add the value of aces
    value += numberOfAces # Add 1 per ace
    for i in range (numberOfAces):
        #if another 10 can be added with busting, do so:
        if value + 10 <= 21:
            value += 10
    return value

def displaycards(cards):
    """Display allthe cards in the cards list."""
    rows = ['', '', '', '', ''] #the text to display on each row

    for i, card in enumerate(cards):
        rows[0] += '___' #print the top line of card
        if card == BACKSIDE:
            #print a cards back
            rows[1] += '|## | '
            rows[2] += '|###| '
            rows[3] += '|_##| '
        else:
            #print the cards front
            rank, suit = card #The card is atuple daata structure

            rows[1] += '|{} | '.format(rank.1just(2))
            rows[2] += '| {} | '.format(suit)
            rows[3] += '|_{}| '.format(rank.rjust(2, '_'))
        
    #print each ow on the string
    for row in rows:
        print(row)

def getMove(playerHand, money):
    """asks the player for theire move, and returns (H)it ,(S)tand
    and (D)ouble down."""
    while True: #Keep looping untill the playr enters a correct move
        #determine what moves a player can make:
        moves = ['(H)it', '(S)tand']

        #the plyer can double down on theire first move which we can tell because they'll have exactly two cards
        if len(playerHand) == 2 and money > 0:
            moves.append('(D)ouble down')

        #Get the players move
        movePrompt = ', '.join(moves) + '> '
        move = input(movePrompt).upper()
        if move in ('H', 'S'):
            return move
        if move == 'D' and '(D)ouble down' in moves:
            return move #player has entered a valid move
        

                                       
                                    




def main():
    print('''Blackjack
     Rules:
          Try to get as close to 21 without going over.
          Kings, Queens, and Jacks are worth 10 points
          Aces are worth 1 or 11 points
          cards 2 through 10 are worth theire face value
          (H)it to take another card
          (S)tand to stop taking cars
          On yur first play, you can (D)ouble down to increse your bet
          but must hit exactly one more time before standing.
          in case of a tie, the bet is returned to player.
          The dealer stops hitting at 17.''')
    money = 5000
    while True: #main game loop
        #check whether the player has run out of money
        if money <= 0:
            print("you're broke!")
            print("Good thing you werent playing with real money")
            print("Thanks for playing!")
            sys.exit()
        
        #let the player enter theire bet for this round
        print('Money:', money)
        bet = getBet(money)

        #give the dealer and player two cards from the deck each:
        deck = getDeck()
        dealerHand = [deck.pop(), deck.pop()]
        playerHand = [deck.pop(), deck.pop()]

        #Hadle player actions:
        print('Bet:', bet)
        while True: #keep looping untill player stands or busts
            displayHands(playerHand, dealerHand, False)
            print()

            #check if the player has bust:
            if getHandValue(playerHand) > 21:
                break
            #get the players move either H,S or D:
            move = getMove(playerHand, money - bet)

            #handle the players actions
            if move == 'D':
                #player is doubling down they can incease their bet
                additionalBet = getBet(min(bet, (money - bet)))
                bet += additionalBet
                print('Bet increased to {}'.format(bet))
                print
        