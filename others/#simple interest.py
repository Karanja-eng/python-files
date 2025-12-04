#simple interest 


#given principal amount, time , rate
def simple_interest(p,t,r):
    print('The principle is', p)
    print('The rate of interest is ', r)
    print('The time period is', t)

    si = (p * r * t)/ 100
    print('The simple interest is ', si)
    return si
simple_interest(8 , 6 , 8)


#while taking input from the user
def simple_interest(p,t,r):
    print('The principle is', p)
    print('The rate of interest is ', r)
    print('The time period is', t)

    si = (p * r * t)/ 100
    print('The simple interest is ', si)

P = int(input('Enter the principal amoununt :'))
T = int(input('Enter the time period :'))
R = int(input('Enter the rate of interest :'))
simple_interest(P, T, R)




