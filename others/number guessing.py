import random
import math

#taking inputs
lower = int(input("Enter lower bound:-"))

upper = int(input("Enter upper bound"))

#generating random integer between lower and upper bound
x = random.randint(lower,upper)
print("\n\tyouve only", round(math.log(upper-lower + 1,2)), "chances to guess the integer!\n")

#initializing the number of guesses
count = 0
#calculation of minimum number of guesses depends o range

while count < math.log(upper - lower + 1,2):
    count += 1

    #taking guessing number as input
    guess = int(input("Guess a number:-"))

    #condition testing
    if x == guess:
        print("congratulations you didi it in ", count, "try")
        #once guessed loop will break
    elif x > guess:
        print("you guessed too small!")
    elif x < guess:
        print("you guessed to high!")

#if guessing is more than required guesses,
# show this output
if count >= math.log(upper - lower + 1,2):
    print("\nThe number is %d" % x)
    print("\tBetter luck next time!")
