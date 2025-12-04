#wind pressure on walls 
Density = 22
b = 4
d = 1.5
H = 6
q = 1

def Direct_stress():
    A = b*d
    V = b * d * H
    P = Density * V
    DS = P/A
    return DS

Direct_Stress = Direct_stress()
print("Direct stress is:",Direct_Stress)

def Bending_stress():
    I = (b * d * d * d ) / 12
    y = d/2
    p = q * b * H
    M = p * (H/2)
    Bs= (M * y) / I 
    return Bs
    
Bending_Stress = Bending_stress()   
print("\nBending stress is:",Bending_Stress)                      
            
def maximum_stress():
    MaxS = Direct_Stress + Bending_Stress
    return MaxS
print("\nMaximum stress is :",maximum_stress())

def minimum_stress():
    MinS = Direct_Stress + Bending_Stress
    return MinS
print("\nMinimum stress is:",minimum_stress())


