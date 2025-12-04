import numpy as np 
import matplotlib.pyplot as plt
#define the length of the beam and loads
span = 10 # total lenght m
span_sections = [0, 5, 10] #position of supports 
point_loads = [(4, -10)] # list of tupples (position, magnitude) for point loads
udl_loads = [(0,5, -2)]  # list of tuples(start,end, magnitude) for udl

#number of sections to plot
n_points = 1000
x = np.linspace(0, span,n_points) #descritize the beam 

#initialise shear force and bending moment 
SF = np.zeros_like(x)
BM = np.zeros_like(x)

#Function to calculate shear force and bending moment due to point load
def calculate_point_loads(SF,BM, point_loads):
    for load_pos, magnitude in point_loads:
        SF += np.where(x >= load_pos, magnitude, 0)
        BM += np.where(x >= load_pos, magnitude * (x - load_pos), 0)
    return SF, BM

#Function to calculate shear force and BM due to UDL
def calculate_udl(SF, BM, udl_loads):
    for start, end, magnitude in udl_loads:
        SF += np.where((x >= start) & (x <= end), magnitude * (x - start), 0)
        SF += np.where(x >= end, magnitude * (end - start), 0)
        BM += np.where((x >))

 

