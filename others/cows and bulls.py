import random

#return list of digits of a number
def getDigits(num):
    return[int(i) for i in str(num)]

#return true if number has no duplicate digits
#otherwise false
def noDuplicates(num):
    num_li = getDigits(num)
    if len(num_li) == len(set(num_li)):
        return True
    else:
        return False
    
#generate a 4 digit number with no repeated digits
def GenerateNum():
    while True:
        num = random.randint(1000,9999)
        if noDuplicates(num):
            return num
        
#Return digits with same num(bulla)
#digits in wrong position cows
def numOfBullscows(num,guess):
    bull_cow =[0, 0]
    num_li = getDigits(num)
    guess_li = getDigits(guess)

    for i,j in zip(num_li,guess_li):
        #common digits present
        if j in num_li:

            #common digit exact match
            if j == i:
                bull_cow[0] += 1

            #common digit match but in wrong positions
            else:
                bull_cow[1] += 1

    return bull_cow
#secret code
num = GenerateNum()
tries = int(input('Enter number of tries: '))

#play game untill correct guess or no tries left
while tries > 0:
    guess = int(input("Enter your guess: "))

    if not noDuplicates(guess):
        print("Number should not have repeated digits. Try again.")
    if guess < 1000 or guess > 9999:
        print("Enter 4 digit number only, try again")
        continue

    bull_cow = numOfBullscows(num,guess)
    print(f"{bull_cow[0]} bulls, {bull_cow[1]} cows")
    tries -1

    if bull_cow[0] == 4:
        print("you guessed right!")
        break
else :
    print(f"you ran out of tries .Number was{num}")

