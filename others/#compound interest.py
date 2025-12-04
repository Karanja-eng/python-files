#compound interest

def compound_interest(principal, rate , time):
    #calculates compound interest
    Amount = principal * (pow((1 + rate / 100),time))
    CI = Amount - principal
    print('compound interest is ', CI)
compound_interest(10000, 10.25, 5)

#compound interesst with input from the user
def compound_interest(principal, rate , time):
    #calculates compound interest
    Amount = principal * (pow((1 + rate / 100), time))
    CI = Amount - principal
    print('compound interest is ', CI)

    #taking input from user
principal = int(input('Enter the principal amount :')) 
rate = int(input('Enter the rate of interest :'))
time = int(input('Enter the time in years :'))

compound_interest(principal,rate,time)  

#without using pow function
p = 1200
t = 2
r = 5
#calculate ci
a = p*(1+(r/100))**t  #formula for amount
ci = a - p
print(ci)


#cI usig for loop
def compound_interest(principal,rate,time):
    Amount = principal
    for i in range (time):
        Amount = Amount * (1 + rate / 100)
    CI = Amount - principal
    print('Compound interest is ')
compound_interest(principal,rate,time)  

