#Calender maker

import datetime

#set up the constants
DAYS =('Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday')
MONTHS =('January','February','Match','April','May','June','July','August','september','October','November','December')

print("Calender maker by Karanja")

while True:
    print("The month for the calender , 1-12:")
    response=input('> ')

    if not response.isdecimal():
        print("Please enter a numerical month, like 3 for Match")

        continue
    
    month = int(response)
    if 1 <= month <= 12:
        break

    print("please enter a number 1-12.")

def getCalenderFor(year,month):
    calText = '' #calText wii contain the string of our calender

    #put the mmonth and year at the top of the calendar:
    calText +=(' '* 34) + MONTHS[month-1] + ' ' + str(year) + '\n'
    #add the days of the week labels to the calender:
    #try changing this to abbreviations : SUN MON, TUE etc
    calText += '...sunday....Monday....Tuesday...Wednesday....Thursday...Friday...Saturday...\n'

    #the horizontal line string that separate weeks
    weekSeparator = ('+----------'* 7) + '+\n'

    #The blank rows have ten spaces in between the | day separators:
    blankRow = ('|          '* 7) + '|\n'

    #Get the first date in the month(Daate time module handles all
    # the complicated calender stuff for us here)

    currentDate = datetime.date(year,month, 1)
    
    #Roll back current date untill it is sunday(weekday() returns 6 for sunday not 0)
    while currentDate.weekday() != 6:
        currentDate -= datetime.timedelta(days=1)

        while True: #loop over each week in the month
            caltext += weekSeparator
            
            #dayNumberRow is the row wih the day number labels
            dayNumberRow = ''
            for i in range(7):
                dayNumberlabel = str(currentDate.day).rust(2)
                dayNumberRow += '|' + dayNumberlabel + (' ' * 8)
                dayNumberRow += datetime.timedelta(days = 1) #Go to next day
                currentDate += datetime.timedelta(days=1) #Go to next day
                dayNmberRow += '|\n' #Add the vertical line after saturday

                #add the day number row and 3 blank rows to the calender Text
                caltext += dayNumberRow
                for i in range(3):
                    caltext += blankRow

                #check if were done with the month:
                if currentDate.month != month:
                    break
    #Add the horizontal line at the very bottom of the calendar
    calText += weekSeparator
    return calText
calText = getCalenderFor(year,month)
print(calText) # Display the calendar

#save the calender to a text ffile
calendarFilename = 'calendar_{}_{}.txt'.format(year, month)
with open(calendarFilename, 'W')as fileObj:
    fileObj.write(calText)
print ('saved to ' + calendarFilename)
