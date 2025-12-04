#factorial of numbers

#using re cursive approach
#the factorial is computed by multiplying the number with the factorial of its preceding number
def factorial(n):
    #single line to finfd factorial
    return 1 if (n==1 or n==0) else n * factorial(n-1)
num = 1
print('factorial of ', num , 'is', factorial(num)) 

#ussing iterative approach
def factorial(n):
    if n < 0:
        return 0
    elif n == 0 or n == 1 :
        return 1
    else:
        fact = 1
        while(n > 1):
            fact *= n
            n -=1
        return fact
num = 5
print('factorial of ', num , 'is', factorial(num)) 

#using ternary operator
#one line solution
def factorial(n):
    #single line to find factorial
    return 1 if (n == 1) or (n == 0) else n * factorial(n - 1)
num = 5
print('factorial of ', num , 'is', factorial(num)) 


#using an inbuilt function 
#using the math.factorial() function which returns the desired factorial
import math
def factorial(n):
    return(math.factorial(n))
num = 5
print('factorial of ', num , 'is', factorial(num)) 

#using numpy.prod
import numpy
n = 5
x = numpy.prod([i for i in range(1, n + 1 )])
print(x)


#prime factorisation method
#initialize the factorial variable to 1
def primeFactors(n):
    factors = {}
    i = 2
    while i *i <= n:
        while n % i == 0:
            if i not in factors:
                factors[i] = 0
            factors[i] += 1
            n //= i
        i += 1
    if n > 1:
        if n not in factors:
            factors[n] = 0
            factors[n] += 1
    return factors
#function to find factorial of a number
def factorial(n):
    result = 1
    for i in range(2, n+1):
        factors = primeFactors(i)
        for p in factors:
            result *= p ** factors[p]
    return result
num = 5
print('factorial of ', num , 'is', factorial(num)) 


