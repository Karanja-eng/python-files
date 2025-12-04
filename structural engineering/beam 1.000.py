
L = 9 #int(input('Enter beam span (m):'))
h = 370 #int(input('Enter beam depth (mm):'))
b = 230# int(input('Enter beam width (mm):'))
fcu = 30#int(input('Enter concrete Fcu (N/m):'))
fy = 500#int(input('Enter reinforcement Fy (N/m):'))
fyv = 500#int(input('Enter stirrups Fyv (N/m):'))
cover = 40#int(input('Enter concrete cover (mm):'))
comp = 16#int(input('Enter diameter of compression bar (mm):'))
tens = 25 #int(input('Enter diameter of tension bar (mm):'))
link = 8#int(input('Enter diameter of links (mm):'))
Gk = 4#int(input('Enter dead load on beam (Kn):'))
Qk = 5#int(input('Enter live load on beam (Kn):'))

#Design load W
W = 1.4*Gk + 1.6*Qk
print(f'{W} KN/mm')

#Moment M
M = W * L**2 / 8
print(f'{M} KN/mm')

#Shear force V (N)
V = W * L / 2
print(f'{V} KN')

#Effective depth d 
d = h - cover - comp/2 - link
print(f'effective depth {d} mm')

#Ultimate moment Mu 
Mu = 0.156 * fcu * b * d**2

def compression_reinforcement():
    di = cover + comp/2
    lever = lever_arm()
    x = (d-lever)/45
    if di/x < 0.37:
        return f'compression string has yielded'
    Asi = ((M-Mu)*10**6)/(0.87 * fy * b * di)
    area = area_stel(lever) + Asi
    print(f'Reinforcement for compression area : {number_of_bars(Asi,comp)}')
    print (f'Reinforcement for Tension Zone : {number_of_bars(area,tens)}')
    Link =links()
    print (Link)
    
def tension_reinforcement():
    lever = lever_arm()
    area = area_stel(lever)
    print (f'Reinforcement for Tension Zone : {number_of_bars(area,tens)}')
    Link =links()
    print (Link)
#Moment coefficient K
def lever_arm():
    K = (M * (10**6))/ (fcu * b * d **2)
    #Lever arm factor Z 
    zd = 0.5 + (0.25 - K/0.9)**(1/2) 
    if zd < 0.95:
        Z = zd * d
    else:
        Z = 0.95 * d
    return Z   
  
def area_stel(Lever_arm):
#Area of steel As
    lever = lever_arm()
    As = (M * (10 ** 6)) / (0.95 * fy * lever )
    print(f'Area  of steel : {As}')
    return As

import numpy as np
import pandas as pd
bars = pd.read_csv('structural engineering/area of group of reinforcement.csv')
bars.index = [6,8,10,12,16,20,25,32,40]

def number_of_bars(Area,Diameter):
    for diameter in bars.index:
        if diameter == Diameter:
            for num_bars in bars.columns:
              area = bars.at[diameter,num_bars]
              if area >= Area :
                 print(f'provide {num_bars} D{diameter}  area {area}mm^2')
                 return num_bars,area
def links():
    shear_stress =( V * 10 **3) / (b * d)
    print(f'Shear stress : {shear_stress} N/mm')
    
    y = ((0.632 * (100 * 943.8/( 250*560 ))) *(1/3)) * ((400/560)*(1/4))  
    Va = y *(fcu/25)**(1/3)
    
    
    def check_for_links():
        if shear_stress< 0.5 * Va:
            print('''No links required but nominal links to
            be provided for structural importance''')
        elif (0.5 *Va) < shear_stress < (Va + 4):
            print('nominal links for whole length of beam')
            asv_v = (0.4 * b ) / (0.95 * fyv)
            print(asv_v)
            return asv_v
        else:
            print('design links')
            asv_v = (b * ( shear_stress-Va)) / (0.95 * 250)
            print(asv_v)
            return asv_v
    
    asv_v = check_for_links()
    
    
    links = pd.DataFrame({
        300:[0.335,0.523,0.753,1.34],
        275:[0.336,0.571,0.822,1.462],
        250:[0.402,0.628,0.904,1.608],
        225:[0.447,0.698,1.004,1.787],
        200:[0.503,0.785,1.13,2.01],
        175:[ 0.575,0.897,1.291,2.297],
        150:[0.671,1.047,1.507,2.68],
        125:[0.805,1.256,1.808,3.216],
        100:[1.006, 1.57,2.26,4.02],
        90:[1.118,1.744,2.511,4.467],
        85:[1.183,1.847,2.659,4.729]
        
    }, columns=[300,275,250,225,200,175,150,125,100,90,85])
    links.index = [8,10,12,16]
    
    
    
    def number_of_bars():
        for diameter in links.index:
           
                for spacing in links.columns:
                    area = links.at[diameter,spacing]
                    if area >= asv_v :
                         return area,spacing,diameter
                         
    area, spacing,diameter = number_of_bars()
    print(f'Stirrups : provide  D{diameter} {spacing}mm c/c value {area}')

if M > Mu :
    print('Compression reinforcement required.')
    compression_reinforcement()
else:
    tension_reinforcement()
    print('Compression reinforcement not required.')
    

