from tkinter import *
def get_data():
    breadth = int(breadth_field.get())
    depth = int(depth_field.get())
    wind_intensity = float(wind_intensity_field.get())
    Density = float(Density_field.get())
    height = int(height_field.get())
    return breadth,depth,wind_intensity,Density,height 

def clear_all():
    breadth_field.delete(0,END)
    depth_field.delete(0, END)
    wind_intensity_field.delete(0, END)
    Density_field.delete(0, END)
    height_field.delete(0, END)

    bending_field.focus_set()
def Direct_stress(breadth,depth,height,Density):
        A = breadth * depth
        V = breadth * depth * height
        P = Density.get_data * V
        DS = P/A
        direct_field. insert(10, Direct_stress)
        return DS

Direct_Stress = Direct_stress()  

def Bending_stress(breadth,depth,height,wind_intensity ):
        moment_inertia = (breadth * pow(depth,3) ) / 12
        y_bar =depth /2
        pressure = wind_intensity * breadth * height
        Moment = pressure * (height /2)
        bending_stress= (Moment * y_bar) / moment_inertia 
        
        bending_field .insrt(10, Bending_stress)
        return bending_stress
    
Bending_Stress = Bending_stress()                   
               
def maximum_stress():
        MaxS = Direct_Stress + Bending_Stress
        maximum_field .insert(10, maximum_stress)
        return maximum_stress

def minimum_stress():
        MinS = Direct_Stress + Bending_Stress
        minimum_Field .insert(10, minimum_stress)



#Driver code 
if __name__ == '__main__':
    root = Tk()



    root.configure(background='black')
    root.geometry('700x500')
    root.title("wind pressure on wall calculator")

   
    #creating labels 
    label1 = Label(root, text = 'Breadth',fg ='black',
                   bg = 'grey')
    label2 = Label(root, text = 'Depth', bg='black', 
                   fg = 'grey')
    label3 = Label(root, text = 'Height', bg='black',
                   fg = 'grey')
    label4 = Label(root, text ='Wind Intensity', bg ='black', 
                   fg = 'grey')
    label5 = Label(root, text= 'Density', bg ='black',
                   fg = 'grey')
    label6 = Label(root, text = 'Drect Stress', bg='black', 
                   fg = 'grey')
    label7 = Label(root, text = 'Bending Stress', bg='black',
                   fg = 'grey')
    label8 = Label(root, text ='Maximum Stress', bg ='black', 
                   fg = 'grey')
    label9 = Label(root, text= 'Minimum Stress', bg ='black',
                   fg = 'grey')
    
    #grid method to place labels in different positions 
    label1.grid(row = 1, column = 0, padx = 10, pady=10)
    label2.grid(row = 2, column = 0, padx = 10, pady=10)
    label3.grid(row = 3, column = 0, padx = 10, pady=10)
    label4.grid(row = 4, column = 0, padx = 10, pady=10)
    label5.grid(row = 5, column = 0, padx = 10, pady=10)
    label6.grid(row = 6, column = 0, padx = 10, pady=10)
    label7.grid(row = 7, column = 0, padx = 10, pady=10)
    label8.grid(row = 8, column = 0, padx = 10, pady=10)
    label9.grid(row = 9, column = 0, padx = 10, pady=10)
    
    #creating an empty box
    #for filling in the information 
    depth_field = Entry(root)
    breadth_field = Entry(root)
    wind_intensity_field = Entry(root) 
    Density_field = Entry(root)
    height_field = Entry(root)
    direct_field = Entry(root)
    bending_field = Entry(root)
    maximum_field = Entry(root)
    minimum_Field = Entry(root)

  



    #placing the widgets at theire positions 
    depth_field.grid(row =1, column = 1, padx = 10, pady = 10)
    breadth_field.grid(row =2, column = 1, padx = 10, pady = 10)
    wind_intensity_field.grid(row =3, column = 1, padx = 10, pady = 10) 
    Density_field.grid(row =4, column = 1, padx = 10, pady = 10)
    height_field.grid(row =5, column = 1, padx = 10, pady = 10)
    direct_field.grid(row =6, column = 1, padx = 10, pady = 10)
    bending_field.grid(row =7, column = 1, padx = 10, pady = 10)
    maximum_field.grid(row =8, column = 1, padx = 10, pady = 10)
    minimum_Field.grid(row =9, column = 1, padx = 10, pady = 10)


    #create a submit button and attach to calculate function
    button1 = Button(root, text='Calculate Direct Stress', bg = 'grey',
                     fg = 'black', command= Direct_stress )
    button2 = Button(root, text='Calculate Bending Stress', bg = 'grey',
                     fg = 'black', command=  Bending_stress)
    button1 = Button(root, text='Calculate Maximum Stress', bg = 'grey',
                     fg = 'black', command= maximum_stress )
    button2 = Button(root, text='Calculate Minimum Stress', bg = 'grey',
                     fg = 'black', command=  minimum_stress)
    button2 = Button(root, text="CLear", bg = 'grey',
                     fg = "black", command= clear_all)

    button1.grid( row = 10, column = 1, pady = 10)
    button2.grid( row = 11, column = 1, pady = 10)
root. mainloop()