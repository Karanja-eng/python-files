import numpy as np
import pandas as pd
import math

def design_beam(L,h,b,fcu,fy,fyv,cover,comp,tens,link,Gk,Qk):
    L = L
    h = h
    b = b
    fcu = fcu
    fy = fy
    fyv = fyv
    cover = cover
    main = comp
    tens = tens
    link = link
    Gk = Gk
    Qk = Qk


    W = 1.4*Gk + 1.6 *Qk
    M = W * L**2 / 8
    V = W * L / 2
    d = h - cover - tens/2 - link
    Mu = 0.156 * fcu * b * d**2
    def compression_reinforcement():
        di  = cover * tens/2
        lever = lever_arm()
        x = (d-lever)/45
        Asi = ((M-Mu)*10**6)/(0.87 * fy * b * di)
        area = area_steel(lever) + Asi
    def Tension_reinforcement():
        lever = lever_arm()
        area = area_steel(lever)

    def lever_arm():
        K = (M * (10**6))/ (fcu * b * d ** 2) 
        zd = 0.5 + (0.25 - K / 0.9) ** (1/2)
        if zd < 0.95:
            Z = zd * d
        else:
            Z = 0.96 * d
        return Z
    def area_steel(lever_arm):
        lever = lever_arm()
        As = (M * (10 ** 6)) / (0.95 * fy * lever)
        return As
    bars = pd.read_csv('area of group of reinforcement.csv')
    bars.index = [6,8, 10,12,16,20,25,32,40]

    def number_of_bars(Area, Diameter):
        for diameter in bars.index:
            if diameter == main:
                for num_bars in bars.columns:
                    area =bars.at[diameter, num_bars]
                    if area >= Area:
                        return num_bars, diameter
    if M > Mu:
        compression_reinforcement()
    else:
        Tension_reinforcement()

    def links():
        shear_stress = (V * 10** 3) / (b * d)
        y = ((0.632 * (100 * 943.8/(250 * 560))) *(1/3)) * ((400/500))
        Va = y * (fcu/25) ** (1/3)

        def check_for_links():
            if shear_stress < 0.5 * Va:
               pass
            elif (0.5 * Va)< shear_stress < (Va + 4):
                asv_v = (0.4 * b) / (0.95 * fyv)
                return asv_v
            else:
                asv_v = (b * (shear_stress - Va)) / (0.95 * 250)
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
                    area = links.at[diameter, spacing]
                    if area >= asv_v:
                        return area, spacing, diameter
        area, spacing, diameter = number_of_bars()

def design_retaining_wall(Uws, theta, BearingP, u, Uwc, fcu, fy, C_wall, C_base, bw, h,hb,bs,bah,wall_primary, wall_secondary):
    H = h + hb
    baw = bw
    bas = bs
    bb = bs + bah + bw
    
    def sin_degrees(theta):
        return math.sin(math.radians(theta))
    ka = (1-sin_degrees(theta)) / (1 + sin_degrees(theta))

    pa = ka * Uws * H
    Fa = 0.5 * pa * H
    WOW = bw * h * Uwc
    WOB =bb * hb *Uwc
    WOS = bs * h * Uws
    TVF = WOW + WOB + WOS

    Ff = u * TVF

    FOS_sliding = Ff / Fa
    if FOS_sliding > 1.5 :
        print('wall is safe from sliding')
    else:
        print("wall is vulnarable to sliding. Reconsider deign")

    M_over = Fa * H/3
    M_res = (WOW * (0.9)) + (WOB * (2.55))
    FOS_overturning = M_res/ M_over
    if FOS_overturning > 2 :
        print('Wall is safe from overunning')
    else:
        print('wall is vulnerable to overturning. Reconsider design')
    
    l_arm_WOW = (bb/2) - (bah + (baw/2))

    l_arm_WOS = (bas/2) - (bah + (baw/2))
    M_base = (Fa * H/3) + (WOW * l_arm_WOW) - (WOS * l_arm_WOS)
    y = M_base/TVF
    if y < bb/6:
        print('load eccentricity lies within the middle third tension unlikely to occur')
    else:
        print('tension is likely to occur in wall. Re design the wall')

    Ptoe = (TVF/bb) + (6 * M_base/(bb**2))
    Pheel = (TVF/bb) - (6 *M_base/(bb**2))

    HF_stem = 0.5 * ka * Uws * (h**2)
    DM_Bwall = 1.4 * HF_stem * h/3

    dw = (hb*1000) - C_wall - (wall_primary/2)

    Mu = 0.156 * fcu * 1000 * (dw**2) * (10**-6)
    if Mu > DM_Bwall :
        print('compression reinforcement is required')
    else:
        print('No compression reinforcement required')

    def spacing_of_bars(effective_depth, moment):
        d = effective_depth

        k = (moment * 10**6)/(fcu * 1000 * (d**2))
        zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
        print(f'z / d : {zd}')
        if zd > 0.95:
            Z = 0.95 * d
            print(f'Z is {Z}')
        elif zd <= 0.95:
            Z = zd * d
            print(f'Z is {Z}')

        As = (moment * 10**6) / (0.87 * fy * Z)
        Asmin = (0.13 * 1000 * (bw*1000))/100
        Spacing = pd.read_csv('bar areas for various bar spacing.csv')
        Spacing .index = [6,8,10,12,16,20,25,32,40]

            
        def number_of_bars(area_steel,bar_diameter):
            for diameter in Spacing.index:
                if diameter == bar_diameter:
                        for spacing in reversed(Spacing.columns):
                            area = Spacing.at[diameter,spacing]
                            if area >= area_steel :
                                return area,spacing,diameter
        
        area, spacing,diameter = number_of_bars(As,wall_primary)
        print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2 in Near face(NF) of wall')
        area, spacing,diameter = number_of_bars(Asmin,wall_secondary)
        print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2 in Front face(NF) of wall')
    spacing_of_bars(dw,DM_Bwall)     
    ps = WOS * (1.4)
    p1 = Ptoe * 1.4
    p2 = Pheel * 1.4 
    p3 = p2 + ((bas*(p1-p2))/4)
    Mc = (ps*bas/2)+(bas * WOB * 1.4 * 1.45 / 4)-(p2 * (bas**2)/2)-((p3-p2)* (bas**2) /(2*3))
    
    Mb = ((p1 * (bah**2))/2) -((bah * WOB *1.4 * bah)/(4*2))
    db = (hb*1000) - C_base - (wall_primary/2)

    def spacing_of_bars(effective_depth):
        k = (Mc * 10**6)/ (fcu * 1000 * (effective_depth**2))
        zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
        print(f'z/d : {zd}')
        if zd > 0.95:
            Z = 0.95 * effective_depth
            print(f'Z is {Z}')
        elif zd <= 0.95:
            Z = zd * effective_depth
            print(f'Z is {Z}')
        Spacing = pd.read_csv('bar areas for various bar spacing.csv')
        Spacing .index = [6,8,10,12,16,20,25,32,40]
        def number_of_bars(area_of_steel,bar_diameter):
            for diameter in Spacing.index:
                if diameter == bar_diameter:
                        for spacing in reversed(Spacing.columns):
                            area = Spacing.at[diameter,spacing]
                            if area >= area_of_steel :
                                return area,spacing,diameter
        Asmin = (0.13 * 1000 * (bw*1000))/100
        As = (Mc * 10**6) / (0.87 * fy * Z)
        area, spacing,diameter = number_of_bars(As,wall_primary)
        area_S_B = (Mb * As)/ Mc
        if area_S_B < Asmin: 
            area_S_B = Asmin
        else: 
            area_S_B = True
        print(f'Area steel for Bottom face: {area_S_B}')
        area, spacing,diameter = number_of_bars(area_S_B,wall_secondary)
        print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2 in bottom face (B) of base')
    spacing_of_bars(db)     

