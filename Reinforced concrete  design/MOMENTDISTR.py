import numpy as np
import matplotlib.pyplot as plt
import io 
import base64

class MomentDisribution:
    def __init__(self, lengths, load_types, loads, load_positions, span_types):
        self.lengths = lengths
        self.load_types = load_types
        self.loads= loads
        self.load_positions = load_positions
        self.span_types = span_types
        self.fixed_end_moments = []
        self.final_moments = []
    
    def calculate_fixed_end_moments(self):
        self.fixed_end_moments = np.zeros((len(self.lengths), 2))
        for i, load_type in enumerate(self.load_types):
            length = self.lengths[i]
            if load_type == 'point':
                load, distance  = self.loads[i]
                if self.span_types[i] == 'cntilever':
                    self.fixed_end_moments[i] = np.array([- load * distance, 0])
                else:
                    position = self.load_positions[i]
                    self.fixed_end_moments[i] = np.array([- load * position * ((length-position)**2) / length ** 2,
                                                          load * (position**2) * (length - position) / length**2 ])
            elif load_type == 'udl':
                load = self.loads[i]
                if self.span_types[i] == 'cantilever':
                    self.fixed_end_moments[i] = np.array([load * length * length/2])

                else:
                    self.fixed_end_moments[i] =np.array([(- load * (length**2) /12),
                                                          (load * (length**2) /12)]) 
            elif load_type == 'both':
                point_load , udl_load = self.loads[i]
                if self.span_types == 'cantilever':
                    self.fixed_end_moments =  np.array([(load * distance) + (load * length  * length / 2)])
                else:
                    M1 = (- udl_load * (length **2) / 12) + ((point_load * position *((length - position) **2) / position**2))
                    M2 = ( udl_load * (length **2) / 12) + ((point_load * position *(length - position) / position**2))
                    