num1 = 16
num2 = 12

sum = num1 + num2
print('sum of', num1, 'and', num2, 'is' , sum)

#to define a function that takes two integes and returns the sum of those two numbers
def add(a, b):
    return a + b
#initialising the variable
num1 = 17
num2 = 12
#function call and store the resuly in sum_of_twonumbers
sum_of_twonumbers = add(num1,num2)
#to print the result
print('sum of {0} and {1} is {2} '. format(num1,num2,sum_of_twonumbers))

num1= 18
num2 = 12
#adding two nos
import operator
su = operator.add(num1,num2)
print('sum of {0} and {1} is {2}'.format(num1, num2,su))

#define a lambda function to add two numbers
add_numbers =lambda x , y : x + y
#take input from the user
num1 = 19
num2 = 15
#call the lambda function to add the the two numbers
result = add_numbers (num1, num2)
#pint the result
print('sum of {0} and {1} is {2}'.format(num1, num2,result))

#define a recursive function to add two numbers
def add_numbers_recursive(x, y):
    if y == 0:
        return x
    else:
        return add_numbers_recursive(x + 1, y - 1)
num1 =  2
num2 = 1

result = add_numbers_recursive(num1,num2)
print('the sum of', num1, 'and', num2, 'is', result)




