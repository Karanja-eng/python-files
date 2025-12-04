#armstrong number
#input : 153
#153 is an armstrong number
#1*1*1 + 5*5*5 + 3*3*3 = 153


#function to calculate x raised to power of y
def power(x , y):
    if y == 0:
        return 1
    if y % 2 == 0:
        return power(x , y // 2) * power(x , y // 2)
    return x * power(x, y // 2) * power(x, y // 2)
#function to calculate order of the number
def order(x):
    #variable to store the number
    n = 0
    while ( x != 0):
        n = n + 1
        x = x // 10
    return n
#function to check whether given number is ermstrong or not
def is_armstrong(x):
    n = order(x)
    temp = x
    sum1 = 0
    while (temp != 0):
        r = temp % 10
        sum1 = sum1 + power(r, n)
        temp = temp // 10
    #if condition sutisfies
    return (sum1 == x)
x = 153
print(is_armstrong(x))
x = 1253
print(is_armstrong(x))


#without using the power function
n = 153
s = n #assigning input value to the s variable
b = len(str(n))
sum1 = 0
while n != 0:
    r = n % 10
    sum1 = sum1 + (r**b)
    n = n // 10
if s == sum1:
    print('The given number', s, 'is an armstrong number')
else:
    print('The given number', s, 'is not an armstrong number')

#using string manipulation
def is_armstrong(num):
    num_str = str(num) #convert the input number into a digit using str(num)
    n = len (num_str) #find lenghth of string using len(num_str) and store it in n
    sum = 0   #initialize avariable sum to 0
    for digit in num_str: #iterate through every digit in the string usig the for loop
        #and convert every digit into an integer using int(digit)
        sum += int(digit)**n #raise each digit to power of n 
    if sum == num: #after loop is complete check whether sum is equal to num
        return True
    else:
        return False
num = 153
print(is_armstrong(num))


#digit by digit sum approach to check for armstrong number
import math
def is_armstrong(num):
    n = num
    numDigits = 0
    sum = 0

    #find number of digits in num
    while n > 0:
        n //= 10
        numDigits += 1
    n = num
    #calculate the sum of digits raised to the power of numDigits
    while n > 0:
        digit = n % 10
        sum += math.pow(digit,numDigits)
        n //= 10
    #check if num is armstrong num or not
    if sum == num:
        return True
    return False
#Example 1
num1 = 1634
if is_armstrong(num1):
    print(num1 ,'is an armstrong number.')
else:
    print(num1, 'Is not an armstrong number')

#example 3
num2 = 120
if is_armstrong(num2):
    print(num2 ,'is an armstrong number.')
else:
    print(num2, 'Is not an armstrong number')



#
def is_armstrong_number(number):
    return sum(int(digit)**len(str(number)) for digit in str(number))
num = 153
if is_armstrong_number(num):
    print(num ,'is an armstrong number.')
else:
    print(num, 'Is not an armstrong number')





         



