imposed =  4
finishes = 1.5
columns_s = 400
fcu =35
fy = 500
cover = 30
slab_w = 3750
slab_d = 150
beam_d = 400
beam_w =300
span = 8.5

def calculate_load():
    self_weight_slab = (slab_d/1000) * 24 * (slab_w/1000)
    self_weight_beam = (beam_w/1000) * 24 * (beam_d/1000) 
    weight_finishes = finishes * (slab_w/1000)
    weight_imposed_load = imposed * (slab_w/1000)
    print(f''' self weight of slab:{self_weight_slab}Kn
    self weight of beam : {self_weight_beam}Kn
    weight of finishes : {weight_finishes}Kn''')
    Gk = self_weight_beam + self_weight_slab + weight_finishes
    Qk = weight_imposed_load
    W = (1.4 * Gk) + (1.6 * Qk)
    F = W * span
    print(f'''Design Uniform distributed load:{W}Knm
    Design load per span {F}Kn''')
    return W,F
W,F = calculate_load()
    
def moments():
    Mo = [0, 0.09, -0.11, 0.07, -0.08]
    mom = [x*F*span for x in Mo]
    E_s = mom[1]
    p_s = mom[2]
    I_S = mom[3]
    I_Sp = mom[4]
    return E_s,p_s,I_S,I_Sp
End_s_m,Pen_s_m,I_span_m,I_support_m = moments()
print(End_s_m)
print(Pen_s_m)
print(I_span_m)






main = 20
link = 8
def bending_tension_moment_reinf(moment):
    
    def effective_depth():
        d = h - cover - main/2 - link

    h = slab_d + beam_d
    
    Lz =0.7 * (span*1000)
    
    breadth = beam_w + Lz/5
    
    Mu = 0.156 * fcu * breadth * (d**2) * (10**-6)
    def lever_arm():
        K = (moment * (10**6))/ (fcu * breadth * d **2)
        
        zd = 0.5 + (0.25 - K/0.9)**(1/2) 
        if zd < 0.95:
            Z = zd * d
        else:
            Z = 0.95 * d
        
    
    import numpy as np
    import pandas as pd
    bars = pd.read_csv('structural engineering/area of group of reinforcement.csv')
    bars.index = [6,8,10,12,16,20,25,32,40]
    
    def number_of_bars(Area,Diameter):
        for diameter in bars.index:
            #if diameter == Diameter:
                for num_bars in bars.columns:
                  area = bars.at[diameter,num_bars]
                  if area >= Area :
                     print(f'\nprovide {num_bars}   D {diameter} area {area} mm^2 ')
                     return diameter, num_bars,area
    
    def compression_reinforcement():
        di = cover + main/2
        x = (d-Z)/45
        if di/x < 0.37:
            return f'compression steelng has yielded'
        Asi = ((moment-Mu)*10**6)/(0.87 * fy * breadth * di)
        
        area = (moment * (10 ** 6)) / (0.87 * fy * Z ) + Asi
        print(f'Reinforcement for compression area : {number_of_bars(Asi,main)}')
        print (f'Reinforcement for Tension Zone : {number_of_bars(area,main)}')
    def tension_reinforcement():
        area =(moment * (10 ** 6)) / (0.87 * fy * Z )
        print(f'area is {area}')
        number_of_bars(area,main)
        print (f'Reinforcement for Tension Zone : {number_of_bars(area,main)}')
        return area
    
    
    if moment > Mu :
        print('Compression reinforcement required.')
        compression_reinforcement()
    else:
        tension_reinforcement()
        print('Compression reinforcement not required.')
    
bending_tension_moment_reinf(max_mom)        
bending_tension_moment_reinf(span_moments)   
bending_tension_moment_reinf(mid_max_mom)





