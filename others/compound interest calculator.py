from tkinter import*

#function for clearing the contents of all empty boxes
def clear_all():
    #whole content of entry boxes is deleted
    principal_field.delete(0, END)
    rate_field.delete(0, END)
    time_field.delete(0, END)
    compound_field.delete(0, END)

    #set focus on the principal field entry box
    principal_field.focus_set()

#function to find compound interest
def calculate_ci():

    #get a content from entry box
    principal = int(principal_field.get())
    rate = float(rate_field.get())
    time = int(time_field.get())

    #calculates the compound interest
    CI = principal* (pow ((1 + rate / 100), time))

    #insert method: inserting the values in the text entry boxes
    compound_field. insert (10, CI)

#Driver code 
if __name__ == '__main__':
    #create a GUI window
    root = Tk()

    #set the background color of the GUI window
    root.configure(background = 'black')

    #set  the configuration GUI window
    root.geometry("400x250")

    #ser the nameof the tkinter window
    root.title("compound interest calculator")

    #create principle amount label
    label1 = Label(root, text = "Principal Amount(Ksh) : ",
                   fg = 'black', bg= 'blue')
    #Rate label
    label2 = Label(root, text = "Rate(%) : ",
                   fg = 'black', bg= 'red')
    #Time label
    label3 = Label(root, text = "Time(years) : ",
                   fg = 'black', bg= 'red')
    #compound interest label
    label4 = Label(root, text = "compound Interest : ",
                   fg = 'black', bg= 'red')
    
    #grid method to place widgets at respective places
    #in table like structures
    #padx keyword argument used to se padding along x- axis
    #pady keyword argument used to set padding along y- axis
    label1.grid(row =1, column = 0, padx = 10, pady = 10)
    label2.grid(row =2, column = 0, padx = 10, pady = 10)
    label3.grid(row =3, column = 0, padx = 10, pady = 10)
    label4.grid(row =5, column = 0, padx = 10, pady = 10)

    #create an entry box
    #for filling or typing the infrmation
    principal_field = Entry(root)
    rate_field = Entry(root)
    time_field = Entry(root)
    compound_field = Entry(root)

    #grid method is used for placing the widgets at respective positions
    #i table like structures
    #padx keyword argument used to se padding along x- axis
    #pady keyword argument used to set padding along y- axis
    principal_field.grid(row =1, column = 1, padx = 10, pady = 10)
    rate_field.grid(row =2, column = 1, padx = 10, pady = 10)
    time_field.grid(row =3, column = 1, padx = 10, pady = 10)
    compound_field.grid(row =5, column = 1, padx = 10, pady = 10)

    #create a submit Buton and attached
    #to calculate_ci function
    button1 = Button(root, text = 'submit', bg = 'red',
                     fg = 'black', command= calculate_ci)
    
    #create a clear button attached to clear_all function
    button2 = Button(root, text = 'clear', bg = 'red',
                     fg = 'black', command= clear_all)
    
    button1.grid(row = 4, column= 1, pady = 10)
    button2.grid(row = 6, column= 1, pady = 10)
    
    





#start the gui
root.mainloop()


