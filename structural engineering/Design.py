import tkinter as tk
from tkinter import ttk

def design_slab (length,width, load):
    #design parameters
    fck = 30 #(Mpa)
    fyd = 500 #(Mpa)
    b = width #(m)
    l = length #(m)
    w = load #(KN/m*2)

    d = E_span/(20 * mod_fctr)
    if d < 155:
        d = 155

    h = d + main/2 + cover
    Gk = (h/1000) * density
    W = ((1.4 * Gk) + (1.6 * Qk)) * 1 * (E_span/1000)
    M = (W * (E_span/1000)) / 8
   
    Mu = 0.156 * fcu * 1000 * ((d/1000) ** 2)
   

    if M < Mu :
        print("No compression reinforcement required.")
    else:
        print("Design for compression reinforcement.")
    k = (M * (10**6)) / (fcu * 1000 * (d**2))
   
    zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
   
    if zd > 0.95:
        Z = 0.95 * d
      
    elif zd <= 0.95:
        Z = zd * d
        
    As = (M * 10**6) / (0.87 * fy * Z)
   
    import numpy as np
    import pandas as pd
    Spacing = pd.read_csv('bar areas for various bar spacing.csv')
    Spacing .index = [6,8,10,12,16,20,25,32,40]


    def number_of_bars():
        for diameter in Spacing.index:
            if diameter == main:
                for spacing in reversed(Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= As :
                        return area,spacing,diameter
                        
    area, spacing,diameter = number_of_bars()
    print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2')  
    
    fs = (5 * fy * As) / (8 * area)
    
    mf = 0.55 + ((477 - fs)/(120 * (0.9 + ((M * (10 **6))/(1000 *(d**2))))))
   
    new_d = E_span / (20 * mf)
    As_min = (0.13 * 1000 *h)/100
 
    V = W/2
    print(f'Shear force on slab is {V}KN')

    U = (V *1000)/(1000 * d)
    print(f'Design shear stress is {U}N/mm^-2')

    y = ((0.632 * (100 * As/(1000 * d)))**(1/3)) * ((400/d)**(1/4))
    D_C_S_St = y * (fcu/25)**(1/3)
    print(f'Design concrete shear stress is {D_C_S_St}')

    if D_C_S_St > U:
        print('No shear reinforcement required.')
    else :
        print('Design for shear reinforcement!')
        return depth, area_of_steel