"""Birthday paradox simulation"""

import datetime
import random

def getBirthdays(numberOfBirthdays):
    """Returns a list of random date objects for birthdays."""
    birthdays = []

    for i in range (numberOfBirthdays):
        #the year is un important provided all birthdays have the same year
        startOfYear = datetime.date(2001, 1, 1)

        #Get random day into the year
        randomNumberofDays = datetime.timedelta(random.randint(0, 364))
        birthday = startOfYear + randomNumberofDays
        birthdays .append(birthday)
    return birthdays

def getMatch(birthdays):
    """Returns the date object of abirthday that occurs more than once in the birthday list"""
    if len(birthdays) == len(set(birthdays)):
        return None #All birthdays are unique so return none
    
    #compare each birthday to every other birthday
    for a,birthdayA in enumerate(birthdays):
        for b, birtdayB in enumerate(birthdays[a + 1:]):
            if birthdayA == birtdayB:
                return birthdayA #return the matching birthday
#display the intro
print('''Birthday paradox by Karanja
      The birthday paradox shows us that in a group of N people ,the odds that two of them
      have matching birthdays is suprisingly large
      This program does a monte carlo simulation(this is, repeated random simulations)
      to explore this concept
      
      (its actually  not a paradox ,its just a suprising result)''')

#set up a tuple of month names in order:
MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep','Oct','Nov','Dec')

while True : #keeop asking untill user enters a valid amount
    print('How many birthdays shall i generate ? (MAX 100)')
    response = input('>')
    if response .isdecimal() and (0 < int(response) <= 100):
        numBDays = int(response)
        break  #user has entered a valid amount
print()

#Generate and display the birthdays
print('here are ', numBDays, 'birthdays:')
birthdays = getBirthdays(numBDays)
for i, birthday in enumerate(birthdays):
    if i != 0:
        #Display a comma for each birthday after the firsst birthday.
        print(', ', end='')

    monthName = MONTHS[birthday.month -1]
    dateText = '{} {}'.format(monthName,birthday.day)
    print(dateText, end='')
print()
print()

#Determine if there are two birthdays that match
match = getMatch(birthdays)

#Display the results:
print('in this simulation, ',end='')
if match != None:
    monthName = MONTHS[match.month -1]
    dateText = '{} {}'.format(monthName, match.day)
    print('multiple people have a birthday on ', dateText)
else:
    print('there are no matching birthdays.')
print()

#Run through 100,000 simulations
print('Generating ', numBDays, 'random birthdays 100,000 times...')
input('Enter to begin....')

print('let\'s run another 100,000 simulations')
simMatch = 0 #how many simulations had matching birthdays in them
for i in range(100_000):
    #report on the progress every 10_000 simulations
    if i % 10_000 == 0:
        print(i, 'simulations run...')
    birthdays = getBirthdays(numBDays)
    if getMatch(birthdays) != None:
        simMatch = simMatch + 1
print('100,000 simulations run.')

#Display simulation results:

probability = round(simMatch / 100_000 * 100, 2)
print('out of 100,000 simulations of ', numBDays, 'people')
print('there was a matching birthday in that group', simMatch, 'times. ')
print('matching birthday in that group', simMatch, 'times. This means')
print('that', numBDays, 'people have a', probability, '% chance of')
print('having a matching birthday in the group.')
print('That\'s probably more than you would think')

