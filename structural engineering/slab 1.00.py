Qk = 20
fcu = 35
fy = 500
E_span = 4250
mod_fctr = 1.4
cover = 25
main = 10
secondary = 8
density = 24

import numpy as np
import pandas as pd
Spacing = pd.read_csv('structural engineering/bar areas for various bar spacing.csv')
Spacing .index = [6,8,10,12,16,20,25,32,40]

## depths
def depths():
    d = E_span/(20 * mod_fctr)
    if d < 155:
        d = 155
    print(f'minimum effective depth is {d}mm')
    h = d + main/2 + cover
    print(f'overall depth of slab is {h}')
    return d, h
d, h = depths()

## loading
def loads():
    Gk = (h/1000) * density
    print(f'dead self weight of beam is {Gk} Kn')
    W = ((1.4 * Gk) + (1.6 * Qk)) * 1 * (E_span/1000)
    print(f'ultimate load is {W}')
    return Gk,W
Gk,W = loads()

## moments
def  Moments():
    M = (W * (E_span/1000)) / 8
    print(f'Design moment : {M} Kn/m')

    Mu = 0.156 * fcu * 1000 * ((d/1000) ** 2)
    print(f"Ultimate moment : {Mu} Kn/m")

    if M < Mu :
        print("No compression reinforcement required.")
    else:
        print("Design for compression reinforcement.")
    return M,Mu
M,Mu = Moments()
## Main steel
def lever_arm():
    k = (M * (10**6)) / (fcu * 1000 * (d**2))
    print(f'K is {k}')
    zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
    print(f'z / d : {zd}')
    if zd > 0.95:
        Z = 0.95 * d
        print(f'Z is {Z}')
    elif zd <= 0.95:
        Z = zd * d
        return Z
        print(f'Z is {Z}')
Z = lever_arm()

def area_steel():
    As = (M * 10**6) / (0.87 * fy * Z)
    print(f'area of steel : {As}mm^2')
    As_min = (0.13 * 1000 *h)/100
    print(f'minimum area of steel is {As_min}mm^2')
    print(f'{As_min} : < : {As} ')
    return As,As_min
As,As_min = area_steel()



def reinforcementS():
    def number_of_bars(Area,Diameter):
        for diameter in Spacing.index:
            if diameter == Diameter:
                for spacing in reversed(Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= Area :
                        return area,spacing,diameter
                        
    area, spacing,diameter = number_of_bars(As,main)
    print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2')

    fs = (5 * fy * As) / (8 * area)
    print(f'design stress : {fs}')
    mf = 0.55 + ((477 - fs)/(120 * (0.9 + ((M * (10 **6))/(1000 *(d**2))))))
    print(f'modification factor : {mf}')
    new_d = E_span / (20 * mf)
    print(f'New effective depth : {new_d}')


    area, spacing,diameter = number_of_bars(As_min,secondary)
    print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2')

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

reinforcementS()


