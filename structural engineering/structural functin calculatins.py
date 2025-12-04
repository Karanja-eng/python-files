import math
import numpy as np
import pandas as pd

Spacing = pd.read_csv('bar areas for various bar spacing.csv')
Spacing.index = [6,8,10,12,16,20,25,32,40]

bars = pd.read_csv('area of group of reinforcement.csv')
bars.index = [6,8,10,12,16,20,25,32,40]


def lever_arm_Z(moment,fcu,breadth,depth):
    K = (moment * (10**6))/ (fcu * b * depth **2)
    zd = 0.5 + (0.25 - K/0.9)**(1/2) 
    if zd < 0.95:
        Z = zd * depth
    else:
        Z = 0.95 * depth
    return Z   

def area_steel(moment,lever_arm,fy):
    As = (moment * (10 ** 6)) / (0.95 * fy * lever_arm )
    return As

def number_of_bars(Area,diameter):
    for diameter in bars.index:
        if diameter >= main:
            for num_bars in bars.columns:
              area = bars.at[diameter,num_bars]
              if area >= Area:
                 
                 return num_bars,diameter,area
    
def spacing_of_bars(Area,diameter):
    for diameter in Spacing.index:
        if diameter == b_D:
            for spacing in reversed(Spacing.columns):
                area = Spacing.at[diameter,spacing]
                if area >= Area :
                    return diameter,spacing,area
                
def ultimate_load(dead_load,Live_load):
    Ul = (1.4*Gk) + (1.6*Qk)
    return Ul

def minimum_area_steel():
    As_min = 100 * B 

# column                
N = 1300 
fy = 460
fcu = 35
percentage_area = 2
def calculate_clumn():
    diameter = 12
    Ag = 1
    while True: 
        Asc = (percentage_area/100)*Ag
        Ac = Ag - Asc
        N_calculated = 0.4 * fcu *Ac + 0.75 * fy * Asc
        if N_calculated >= N *1000:
            break
        else:
            Ag += 1 
    side1 = (Ag)**(1/2)
    def round_up_to_next_25(number):
        return math.ceil(number/25) * 25
    side = round_up_to_next_25(side1)
    As = 2/100 *(side**2)
    bars = bars[['4','6','8']]
    
    number_of_bars(As,)
    Diameter = number_of_bars()
    
    def diameter_links():
        x = (1/4) * Diameter
        y = 6
        if x > y:
            if x <=8:
                return 8
        elif x < y:
            return y
    diam=diameter_links()

    def spacing_links():
        a = 12 * Diameter
        b = side
        if a > b :
            return f'provide D{diam} {b}mm c/c'
        else:
            if a < side:
                return f'provide D{diam} {side}mm c/c'
        
    spacing_links()




GK = 1000 
QK = 300 
B_capacity = 250 
h = 500
density = 24
S_c = 400
b_D = 20
c = 50
fcu = 35
fy = 450

def calculate_pad_foundation():

    O_W = (10/100) * (QK + GK)
    P = (GK + QK) + O_W
    P_A = P / B_capacity
    #length of square base 
    S = (P_A) **(1/2) * 1000

    def round_up_to_next_25(number):
        return math.ceil(number/25) * 25
    S = round_up_to_next_25(S) /1000

    #check for self weight of base
    def check_self_weight():
        sw = S * S * (h * (10**(-3))) * density
        if sw <= O_W:
            print('assumed self weight correct')
            print(f'{sw} KN')
        else :
            print('Assumed self weight incorrect. Please adjust')
        return sw
        
    check_self_weight()

    W = (1.4 * GK) + (1.6 * QK)
    print(f'{W} KN')

    #Earth pressure Ps
    Ps = W / P_A
    print(f'{Ps} KN/m^-2')

    x = (S - (S_c * 10**(-3))) / 2
    print(f'x is {x}  m')

    M = Ps * (x ** 2) / 2
    print(f'M is {M} KN/m^2')

    d = h - c - (b_D/2)
    print(f'{d} mm')

    def Ultimate_Moment(fcu,d):
        Mu = 0.156 * fcu * 1000 * (d ** 3 )
        
        print(f'{Mu} Kn/m')
        if Mu >= M :
            print("No compression reinforcement required")
        else:
            print("Compression reinforcement required")
        return Mu
    Ultimate_Moment(fcu,d)
    def area_of_steel():
        K = (M * (10**6)) / (fcu * 1000 * (d ** 3))
        print(f'k is {K} ')
        
        zd = 0.5 + ((0.25 - (K/0.9))**(1/2))
        if zd <= (0.95 ):
            z = zd * d
            print("correct")
            print(f" z is {z}" )
            
        else:
            z = 0.95 * d
            print('incorrect')
            print(f" z is {z}" )
            
            
        def a_s():
            nonlocal z
            a_st = (M * 10 **6) / (0.95 * 460 * z)
            #print(f"area of steel is {a_st} mm^2 ")
            #print(f'area of steel is {a_st}')
            return a_st
            
        a_s()
        return a_s()
    area_of_steel()    

    import numpy as np
    import pandas as pd

    Spacing = pd.read_csv('bar areas for various bar spacing.csv')
    Spacing.index = [6,8,10,12,16,20,25,32,40]

    def number_of_bars():
        for diameter in Spacing.index:
            if diameter == b_D:
                for spacing in reversed(Spacing.columns):
                    
                    area = Spacing.at[diameter,spacing]
                    if area >= area_of_steel() :
                        
                        return area,spacing,diameter
                        
                        

    area, spacing,diameter = number_of_bars()
    print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2')

    P_S_P = (S_c * 4) + (8 * 1.5 * d )
    A_W_P = (S_c + (3 *d))**2
    U_P_F = Ps * (P_A - (A_W_P * 10 ** -6) )
    D_P_S_T = (U_P_F * 10 ** 3) / (P_S_P * d)
    y = ((0.632 * (100 * area/(1000 * d)))**(1/3)) * ((400/d)**(1/4))
    D_C_S_ST = y * (fcu/25)**(1/3)
    if D_C_S_ST >D_P_S_T:
        print(f'punching shear stress deph of {h}mm sufficient punching failure unlikely to occur')
    else:
        print('increase depth')
    umax = (W * 10**3)/(S_c*4 *d)
    
    if umax < (0.8 * ((fcu)**(1/2))):
        print ('base is safe against shear')
    else:
        print('Base is not safe against shear! reconsider design')

    C = ((S * 1000)/2) - (S_c/2) - d
    U_S_F = Ps * ((S) * (C *10**-3))
    U = (U_S_F *10**3) / (1000 * d)
    if U < D_C_S_ST:
        print('no shear reinforcement required')
    else:
        print('Design for shear reinforcement')

    area, spacing,diameter = number_of_bars()
    return f'provide  D{diameter} {spacing}mm c/c area {area}mm^2'

    L = 5

L = 5
h = 600
b = 250
fcu = 35
fy = 460
fyv = 250
cover = 20
main = 20
link = 10
Gk = 25
Qk = 20
def calculate_beam():


    W = 1.4*Gk + 1.6*Qk
    M = W * L**2 / 8
    V = W * L / 2
    d = h - cover - main/2 - link
    Mu = 0.156 * fcu * b * d**2
    if M > Mu :
        print('Compression reinforcement required.')
    else:
        print('Compression reinforcement not required.')
    K = (M * (10**6))/ (fcu * b * d **2)
    zd = 0.5 + (0.25 - K/0.9)**(1/2) 
    if zd < 0.95:
        Z = zd * d
        
    else:
        Z = 0.95 * d
        
    As = (M * (10 ** 6)) / (0.95 * fy * Z )  
    import numpy as np
    import pandas as pd
    bars = pd.read_csv('area of group of reinforcement.csv')
    bars.index = [6,8,10,12,16,20,25,32,40]

    def number_of_bars():
        for diameter in bars.index:
            if diameter == main:
                for num_bars in bars.columns:
                    area = bars.at[diameter,num_bars]
                    if area >= As :
                        print(f'provide {num_bars} D{diameter}  area {area}mm^2')
                        return num_bars,area
   
    num_bars,area = number_of_bars()
    shear_stress =( V * 10 **3) / (b * d)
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
    check_for_links()
    asv_v = check_for_links()
    links = pd.DataFrame({
        85:[1.183,1.847,2.659,4.729],
        90:[1.118,1.744,2.511,4.467],
        100:[1.006, 1.57,2.26,4.02], 
        125:[0.805,1.256,1.808,3.216],
        150:[0.671,1.047,1.507,2.68],
        175:[ 0.575,0.897,1.291,2.297], 
        200:[0.503,0.785,1.13,2.01], 
        225:[0.447,0.698,1.004,1.787],
        250:[0.402,0.628,0.904,1.608],
        275:[0.336,0.571,0.822,1.462],
        300:[0.335,0.523,0.753,1.34]
        
    }, columns=[85,90,100,125,150,175,200,225,250,275,300])
    links.index = [8,10,12,16]
    def spacing_of_links():
    for diameter in links.index:
        
                for spacing in links.columns:
                    area = links.at[diameter,spacing]
                    if area >= asv_v :
                        return area,spacing,diameter
                        
    area, spacing,diameter = spacing_of_links()
    print(f'Stirrups : provide  D{diameter} {spacing}mm c/c value {area}')
                  
