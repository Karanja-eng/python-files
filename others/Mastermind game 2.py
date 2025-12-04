import random
#the rand range function generates a random number within the specified range

num = random.randrange(1000, 10000)

n = int(input("Guess the 4 digit number"))

#conditions to test the quality of the guess made
#programm initiates if true

if (n == num):
    print("Great you guessed the number in just 1 try! Your a MASTERMIND!")
else:
    #ctr variable initialized
    #it will keep count of tries the player takes to guess the number
    ctr = 0
    #while loop continues as long as the player 
    #fails to guess the number correctly
    while(n != num):
        #variable increaments every time the loop
        #is excecuted,giving an idea of hoew many guesses were made
        ctr += 1

        count = 0
        #explicit type conversion of an integer to astring
        #inorder to ease extraction of digits

        n = str(n)

        #explicit type conversion of string to integer
        num = str(num)

        #correct[] list stores digits which are correct
        correct = []
        #for loop runs 4 times since the number has 4 digits
        for i in range (0, 4):
            #checking for quality of digits
            if(n[i] == num[i]):
                #number of digits guessed correctly increaments

                count += 1
                #hence the digits are stored in correct[]
                correct.append(n[i])
            else:
                continue
        #when not all the digits are guessed correctly
        if (count < 4) and (count != 0):
            print("Not quite the number but you did get", count, "digit(s) correct.")
            print("Also these numbers in your input were correct.")

            for k in correct:
                print(k, end ='')

            print('\n')
            print('\n')
            n = int(input("Enter your next choice of numbers:"))

            #when none of the digits are guessed correctly
        elif(count == 0):
            print("None of the numbers in your input match")
            n = int(input("Enter your next choice of numbers:"))

    if n == num:
        print("Youve become a MASTERMIND")
        print("it tookyou only", ctr, "tries" )

