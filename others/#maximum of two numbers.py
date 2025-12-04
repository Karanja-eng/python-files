
#maximum of two numbers
#using else
def maximum(a,b):
    if a >= b:
        return a 
    else:
        return b
a = 2
b = 4
print(maximum(a,b))

#values passed as arguments
a = 2 
b = 4
maximum =max(a,b)
print(maximum)

#using ternary operator
#operators that evaluate something based on condition being true or false
#it simply allowa testing of a condition in single line
a= 2
b= 4
print(a if a >=b else b)

#using lambda function
a=2; b=4
maximum = lambda a,b: a if a > b else b
print(f'{maximum(a,b)} is a maximum number ')

#using list comprehension
a=2; b=4
x = [ a if a > b else b]
print(' maximum number is:', x)

#using sort() method
a = 2
b = 4
x=[a,b]
x.sort()
print(x[1])




