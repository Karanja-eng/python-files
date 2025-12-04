from tkinter import *


class wind_pressure_calculator:

    def __init__(self):
        window = Tk()
        window.geometry('500x700')
        window.configure(bg='grey')
        window.title('Wind pressuere calculator')

        Label(window, text ='Wind intensity').grid(row = 0,
                                          column = 1, padx=10,pady=10)
        Label(window, text ='Depth').grid(row = 1,
                                          column = 1, padx=10,pady=10)
        Label(window, text='Breadth').grid(row = 2,
                                           column = 1, padx=10,pady=10)
        Label(window, text ='Height').grid(row = 3,
                                          column=1, padx=10, pady=10)
        Label(window, text='Density').grid(row = 4,
                                           column = 1, padx=10, pady=10)
        Label(window, text ='cross sectional area').grid(row = 5,
                                          column = 1, padx=10,pady=10)
        Label(window, text='volume').grid(row = 6,
                                           column = 1, padx=10,pady=10)
        Label(window, text ='Force P').grid(row = 7,
                                          column=1, padx=10, pady=10)
        Label(window, text='Direct Stress').grid(row = 8,
                                           column = 1, padx=10, pady=10)
        Label(window, text ='wind pressure').grid(row = 9,
                                          column = 1, padx=10,pady=10)
        Label(window, text='Moment').grid(row = 10,
                                           column = 1, padx=10,pady=10)
        Label(window, text ='MoI').grid(row = 11,
                                          column=1, padx=10, pady=10)
        Label(window, text='y').grid(row = 12,
                                           column = 1, padx=10, pady=10)
        Label(window, text ='Bending stress').grid(row = 13,
                                          column = 1, padx=10,pady=10)
        Label(window, text='Maximum stress').grid(row = 14,
                                           column = 1, padx=10,pady=10)
        Label(window, text ='Minimum stress').grid(row = 15,
                                          column=1, padx=10, pady=10)
        
       

        #Taking imputs
        self.wind_intensity_var = StringVar()
        Entry(window, textvariable=self.wind_intensity_var,
                                        justify = RIGHT).grid(row = 0, column = 2)
        self.Breadth_var = StringVar()
        Entry(window, textvariable=self.Breadth_var,
                                        justify = RIGHT).grid(row = 1, column = 2)
        self.Depth_var = StringVar()
        Entry(window, textvariable= self.Depth_var,
                                    justify= RIGHT ).grid(row=2,column= 2)
        
        self.Height_var = StringVar()
        Entry(window, textvariable=self.Height_var,
                                        justify = RIGHT).grid(row = 3, column = 2)
        self.Densityvar = StringVar()
        Entry(window, textvariable= self.Densityvar,
                                    justify= RIGHT ).grid(row=4,column=2)
        
        self.Cross_sectional_areaVar = StringVar()
        Entry(window, textvariable=self.Cross_sectional_areaVar,
                                        justify = RIGHT).grid(row = 5, column = 2)
        self.Volumevar = StringVar()
        Entry(window, textvariable= self.Volumevar,
                                    justify= RIGHT ).grid(row=6,column= 2)
        
        self.Force_P_var = StringVar()
        Entry(window, textvariable=self.Force_P_var,
                                        justify = RIGHT).grid(row = 7, column = 2)
        self.Direct_stress_var = StringVar()
        Entry(window, textvariable= self.Direct_stress_var,
                                    justify= RIGHT ).grid(row=8,column= 2)
        
        self.wind_pressure_var = StringVar()
        Entry(window, textvariable=self.wind_pressure_var,
                                        justify = RIGHT).grid(row = 9, column = 2)
        self.Moment_var = StringVar()
        Entry(window, textvariable= self.Moment_var,
                                    justify= RIGHT ).grid(row=10,column= 2)
        
        self.MoI_var = StringVar()
        Entry(window, textvariable=self.MoI_var,
                                        justify = RIGHT).grid(row = 11, column = 2)
        self.y_var = StringVar()
        Entry(window, textvariable= self.y_var,
                                    justify= RIGHT ).grid(row=12,column= 2)
        
        self.Bending_stress_var = StringVar()
        Entry(window, textvariable=self.Bending_stress_var,
                                        justify = RIGHT).grid(row = 13, column = 2)
        self.maximum_stress_var = StringVar()
        Entry(window, textvariable= self.maximum_stress_var,
                                    justify= RIGHT ).grid(row=14,column= 2)
        
        self.minimum_stress_var = StringVar()
        Entry(window, textvariable=self.minimum_stress_var,
                                        justify = RIGHT).grid(row = 15, column = 2)
        

        #buttons
        button_CSA = Button(window, text='compute CSA').grid(row = 5, column=3)
        button_volume = Button(window, text='compute volume').grid(row = 6, column= 3)
        button_P = Button(window, text='Compute Force P').grid(row = 7, column=3)
        button_direct_stress = Button(window, text='compute Direct stress').grid(row = 8, column=3)
        button_wind_pressure = Button(window, text='compute wind pressure ').grid(row = 9, column= 3)
        button_moment = Button(window, text='Compute moment').grid(row = 10, column=3)
        button_MoI = Button(window, text='compute MoI').grid(row = 11, column=3)
        button_Y_bar = Button(window, text='compute Y Bar').grid(row = 12, column= 3)
        button_bending_stress= Button(window, text='Compute Bending Stress',
                                      command=self.Bending_stress).grid(row = 13, column=3)
        button_maximum_stress= Button(window, text='compute maximum stress').grid(row = 14, column=3)
        button_minimum_stress = Button(window, text='compute minimum stress').grid(row = 15, column= 3)
        
        window.mainloop()


    def Direct_stress(self):
        area =int( self.Breadth_var.get()) * int( self.Depth_var.get())
        self.Cross_sectional_areaVar.set(format(area, '10.2f'))

        Volume  = int(self.Breadth_var.get()) * int(self.Depth_var.get()) * int(self.Height_var.get())
        self.Volume_var.set(format(Volume, '10.2f'))

        force = int(self.Density_var.get()) * Volume
        self.Force_P_var.set(format(force, '10.2f'))

        DirectStress = force/area
        self.Direct_stress_var.set(format(DirectStress, '10.2f'))
        


    def Bending_stress(self):
        moment_inertia = (int(self.Breadth_var.get()) * pow(int(self.Depth_var.get()) ,3) ) / 12
        self.MoI_var.set(format(moment_inertia, '10.2f'))

        y_bar = int(self.depth_var.get()) /2
        self.y_var.set(format(y_bar, '10.2f'))

        pressure = float(self.wind_intensity_var.get()) * int(self.Breadth_var.get()) * int(self.Height_var.get())
        self.wind_pressure_var.set(format(pressure, '10.2f'))

        Moment = pressure * (int(self.Height_var.get()) /2)
        self.Moment_var.set(format(Moment, '10.2f'))

        bending_stress= (Moment * y_bar) / moment_inertia 
        self.Bending_stress_var.set(format(bending_stress, '10.2f'))
        
                          
               
    def maximum_stress(self):
        MaxS = self.Direct_stress + self.Bending_stress
        self.maximum_stress_var.set(format(MaxS, '10.2f'))



    def minimum_stress(self):
        MinS = self.Direct_stress - self.Bending_stress
        self.minimum_stress_var.set(format(MinS, '10.2f'))




wind_pressure_calculator()