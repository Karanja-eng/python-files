import tkinter as tk 

#create a new tkinter window 
master = tk.Tk()

#assigning a atitle 
master.title("MARKSHEET")

#specifying geometry for window size 
master.geometry("700x250")

#declaring objects for entering data 
e1 = tk.Entry(master)
e2 = tk.Entry(master)
e3 = tk.Entry(master)
e4 = tk.Entry(master)
e5 = tk.Entry(master)
e6 = tk.Entry(master)
e7 = tk.Entry(master)

#function t display the total subjects 
#credits and total credits sgpa according to grades entered 
def display():

    #variable to store total matrks 
    tot = 0
    #10* number of subject cewdits 
    #give total credits for grade A
    if e4.get() == 'A':
        tk.Label(master, text= '40').grid(row = 3, column = 4)
        tot += 40
    
    if e4.get() == "B":
        tk.Label(master, text = '40').grid(row = 3, column = 4)
        tot += 36
   
    if e4.get() == "C":
        tk.Label(master, text='32').grid(row = 3 , column = 4)
        tot += 32
    
    if e4.get() == "D":
        tk.Label(master, text='28').grid(row = 3 , column = 4)
        tot += 28
   
    if e4.get() == "P":
        tk.Label(master, text='24').grid(row = 3 , column = 4)
        tot += 24
    
    if e4.get() == "F":
        tk.Label(master, text='0').grid(row = 3 , column = 4)
        tot += 0
    
    if e5.get() == 'A':
        tk.Label(master, text= '40').grid(row = 3, column = 4)
        tot += 40
    
    if e5.get() == "B":
        tk.Label(master, text = '40').grid(row = 3, column = 4)
        tot += 36
   
    if e5.get() == "C":
        tk.Label(master, text='32').grid(row = 3 , column = 4)
        tot += 32
    
    if e5.get() == "D":
        tk.Label(master, text='28').grid(row = 3 , column = 4)
        tot += 28
   
    if e5.get() == "P":
        tk.Label(master, text='24').grid(row = 3 , column = 4)
        tot += 24
    
    if e5.get() == "F":
        tk.Label(master, text='0').grid(row = 3 , column = 4)
        tot += 0

    if e6.get() == 'A':
        tk.Label(master, text= '40').grid(row = 3, column = 4)
        tot += 40
    
    if e6.get() == "B":
        tk.Label(master, text = '40').grid(row = 3, column = 4)
        tot += 36
   
    if e6.get() == "C":
        tk.Label(master, text='32').grid(row = 3 , column = 4)
        tot += 32
    
    if e6.get() == "D":
        tk.Label(master, text='28').grid(row = 3 , column = 4)
        tot += 28
   
    if e6.get() == "P":
        tk.Label(master, text='24').grid(row = 3 , column = 4)
        tot += 24
    
    if e6.get() == "F":
        tk.Label(master, text='0').grid(row = 3 , column = 4)
        tot += 0
    
    if e7.get() == 'A':
        tk.Label(master, text= '40').grid(row = 3, column = 4)
        tot += 40
    
    if e7.get() == "B":
        tk.Label(master, text = '40').grid(row = 3, column = 4)
        tot += 36
   
    if e7.get() == "C":
        tk.Label(master, text='32').grid(row = 3 , column = 4)
        tot += 32
    
    if e7.get() == "D":
        tk.Label(master, text='28').grid(row = 3 , column = 4)
        tot += 28
   
    if e7.get() == "P":
        tk.Label(master, text='24').grid(row = 3 , column = 4)
        tot += 24
    
    if e7.get() == "F":
        tk.Label(master, text='0').grid(row = 3 , column = 4)
        tot += 0
    
    #to display total credits 
    tk.Label(master, text=str(tot)).grid(row = 7, column = 4)

    #to display SGPA
    tk.Label(master, text = str(tot/15)).grid(row =8, column = 4)

#end of display fuction 
#label to enter name 
tk.Label(master, text = 'Name').grid(row=0, column=0)
tk.Label(master, text = 'Reg No').grid(row=0, column=3)
tk.Label(master, text = 'Roll.No').grid(row=1, column=0)

#Labels for serial numbers 
tk.Label(master, text = 'SRL. No').grid(row=2, column=0)
tk.Label(master, text = '1').grid(row=3, column=3)
tk.Label(master, text = '2').grid(row=4, column=0)
tk.Label(master, text = '3').grid(row=5, column=0)
tk.Label(master, text = '4').grid(row=6, column=3)

#label for serial subject codes 
tk.Label(master, text = 'Subject').grid(row=2, column=1)
tk.Label(master, text= 'CS 201').grid(row = 3, column = 1)
tk.Label(master, text = 'CS 202').grid(row=4, column=1)
tk.Label(master, text = 'CS 203').grid(row=5, column=1)
tk.Label(master, text = 'Roll.No').grid(row=1, column=0)





    
    
    
    
    
    
    
    
    
    
    
    
    
        
    

master.mainloop()
