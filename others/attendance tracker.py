import openpyxl
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

#loading the excell sheet
book = openpyxl.load_workbook('D:\\attendance.xlsx')

#choose the sheet
sheet = book('sheet1')
#counting number of rows /students 
r = sheet.max_row
#variable for looping for input
resp = 1
#counting number of columns /subjects
c = sheet.max_column
#list of students to remind
l1 = []

# to concatinate list of roll numbers with lack of attendance
l2 = []

#list of rol numbers with lack of attendance
l3 = []

#staff mail ids
staff_mails = ['denorasdento@gmail.com','karanja78@gmail.com']

#warning messages
m1 = 'warning!!! you can take one  more day leave for CI class'
m2 = 'warning!!! you can take only one more day leave for python class'
m3 = 'warning!!!  you can take only one more day leave for DM class'

def savefile():
    book.save(r'D:\\attendance.xlsx')
    print('saved')

def check(no_of_days, row_num, b)
    # to use the globally declared lists and strings
    global staff_mails
    global l2
    global l3

    for students in range(0, len(row_num)):
        #if total no.of.leaves equals threshhold
        if no_of_days[student] is 2:
            if b is 1:

                #mail id appending
                l1.append(sheet.cell(row=row_num[student], column=2).value)
                mailstu(11, m2) #sending mail
            elif b is 2:
                l1.append(sheet.cell(row=row_num[student], column=2).value)
                mailstu(11, m2)
            else:
                11.append(sheet.cell(row=row_num[student], column=2).value)
                mailstu(11, m3)
        elif no_of_days[student] >2:
            if b is 1:

                #adding roll no
                12 = 12+str(sheet.cell(row=row_num[student], column=1).value)

                #student mail id appending
                13.append (sheet.cell(row=row_num[student], column=2).value)
                subject = 'CI' #subject based on the code number

            elif b is 2:
                12 = 12+str(sheet.cell(row=row_num[student], column=1).value)
                subject = 'python'
            else:
                12 = 12+str(sheet.cell(row =row_num[student], column=1).value)
                13.append(sheet.cell(row_num[student], column=2).value)
                subject = 'Data mining'
        #if threshold crossed,modify the message
        if 12 != "" and len(13) != 0:

            #message the student
            msg1 = "you have lack of attendance in " + subject + "!!!"

            #message for staff
            msg2 = 'the following student have lack of attendance in your subject '  



    

