import numpy as np  
import matplotlib.pyplot as plt  

class MomentDistribution:  
    def __init__(self, lengths, load_types, loads,span_types):  
        self.lengths = lengths  
        self.load_types = load_types  
        self.loads = loads  
        self.span_types = span_types
        self.fixed_end_moments = []  
        self.final_moments = []  

    def calculate_fixed_end_moments(self):  
        self.fixed_end_moments = np.zeros((len(self.lengths), 2))  # 2 moments per span  
        for i, load_type in enumerate(self.load_types):  
            length = self.lengths[i]  
            if load_type == 'point':  
                load, distance = self.loads[i]  # Unpack load and distance  
                if self.span_types[i] == 'cantilever':  
                    # Moment for a cantilever point load  
                    self.fixed_end_moments[i] = np.array([-load * distance, 0])  
                else:  
                    # Moment for a simply supported point load  
                    self.fixed_end_moments[i] = np.array([-load * length / 4, -load * length / 4])  
            elif load_type == 'udl':  
                load = self.loads[i]  
                self.fixed_end_moments[i] = np.array([-load * length ** 2 / 12, -load * length ** 2 / 12])  
            elif load_type == 'both':  
                point_load, udl_load, distance = self.loads[i]  # Unpack for both loads  
                if self.span_types[i] == 'cantilever':  
                    M1 = -point_load * distance  
                    M2 = 0  
                else:  
                    M1 = -point_load * length / 4 - (udl_load * length ** 2 / 12)  
                    M2 = -point_load * length / 4 - (udl_load * length ** 2 / 12)  
                self.fixed_end_moments[i] = np.array([M1, M2])  

    

    def calculate_stiffness_factors(self):  
        self.stiffness_factors = []  
        EI = 1  # Placeholder for EI, should be provided or calculated  
        for i in range(len(self.lengths) + 1):  
            if (i == 0 and self.span_types[i] == 'cantilever') or i == len(self.lengths):  
                k = (3/4) * (4 * EI / 10)  # Pinned stiffness  
            else:  
                k = (4 * EI / 10)  # Fixed stiffness  
            self.stiffness_factors.append(k)  
        self.stiffness_factors = np.array(self.stiffness_factors, dtype=np.float64) 

    def distribute_moments(self):  
        moments = np.array(self.fixed_end_moments, dtype=np.float64)  
        convergence_threshold = 1e-6  
        max_iterations = 1000  
        iteration = 0  
        
        while iteration < max_iterations:  
            new_moments = np.zeros_like(moments)  
            for i in range(len(moments)):  
                M1, M2 = moments[i]  

                k1 = self.stiffness_factors[i]  
                k2 = self.stiffness_factors[i + 1] if (i + 1) < len(self.stiffness_factors) else 0  

                total_stiffness = k1 + k2  

                # Avoid division by zero  
                if total_stiffness > 0:  
                    df1 = k1 / total_stiffness  
                    df2 = k2 / total_stiffness  
                else:  
                    df1, df2 = 0, 0  

                try:  
                    M1_dist = M1 * df1 if df1 > 0 else 0  
                    M2_dist = M2 * df2 if df2 > 0 else 0  

                    new_moments[i, 0] = np.clip(M1 + 0.5 * (M2 - M1_dist), -1e6, 1e6)  
                    if i + 1 < len(new_moments):  
                        new_moments[i + 1, 0] = np.clip(M1_dist, -1e6, 1e6)  
                    new_moments[i, 1] = np.clip(M2 + 0.5 * (M1 - M2_dist), -1e6, 1e6)  

                except Exception as e:  
                    print(f"Error at Span {i + 1}: {e}")  

            max_diff = np.max(np.abs(new_moments - moments))  
            if max_diff < convergence_threshold:  
                break  
            moments = new_moments  
            iteration += 1  

        if iteration == max_iterations:  
            print("Warning: Maximum iterations reached without convergence.")  

        self.final_moments = moments  

    def display_results(self):  
        print("Fixed End Moments (FEM):")  
        for fem in self.fixed_end_moments:  
            print(f"{fem}")  

        print("\nFinal Moments at Supports:")  
        for final_moment in self.final_moments:  
            print(f"{final_moment}")  

    def plot_diagrams(self):  
        num_spans = len(self.lengths)  
        total_length = np.sum(self.lengths)  
        positions = np.cumsum(np.insert(self.lengths, 0, 0))  # x positions of the spans  

        # Shear Force Calculation  
        shear_forces = np.zeros(num_spans + 1)  
        for i, load_type in enumerate(self.load_types):  
            if load_type == 'point':  
                load = self.loads[i]  
                shear_forces[i + 1] -= load  # Point load acts downwards  
            elif load_type == 'udl':  
                load = self.loads[i]  
                shear_forces[i + 1] -= load * self.lengths[i]  # UDL contributes to shear  
            elif load_type == 'both':  
                point_load, udl_load = self.loads[i]  
                shear_forces[i + 1] -= (point_load + udl_load * self.lengths[i])  # UDL + Point  

        # Integrate to find shear forces at supports  
        for i in range(1, num_spans + 1):  
            shear_forces[i] += shear_forces[i - 1]  

        # Bending Moment Calculation  
        bending_moments = np.zeros(num_spans + 1)  
        for i in range(num_spans):  
            bending_moments[i + 1] = bending_moments[i] + shear_forces[i] * self.lengths[i]  

        # Create diagrams  
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))  

        # Shear Force Diagram  
        ax1.plot(positions, shear_forces, drawstyle='steps-post', marker='o', color='blue')  
        ax1.axhline(0, color='black', linewidth=0.5, linestyle='--')  
        ax1.set_title('Shear Force Diagram')  
        ax1.set_xlabel('Position Along Beam (m)')  
        ax1.set_ylabel('Shear Force (kN)')  
        ax1.grid()  

        # Bending Moment Diagram  
        ax2.plot(positions, bending_moments, drawstyle='steps-post', marker='o', color='red')  
        ax2.axhline(0, color='black', linewidth=0.5, linestyle='--')  
        ax2.set_title('Bending Moment Diagram')  
        ax2.set_xlabel('Position Along Beam (m)')  
        ax2.set_ylabel('Bending Moment (kN*m)')  
        ax2.grid()  

        fig.tight_layout()  
        plt.show()  

    def plot_loads(self):  
        total_length = np.sum(self.lengths)  
        load_positions = []  
        for i, load_type in enumerate(self.load_types):  
            load_pos = np.sum(self.lengths[:i]) + self.lengths[i] / 2  
            load_positions.append((load_pos, self.loads[i]))  

        # Create the line diagram  
        plt.figure(figsize=(10, 2))  
        plt.hlines(0, 0, total_length, colors='black')  
        plt.xlim(-1, total_length + 1)  

        for pos, load in load_positions:  
            if isinstance(load, tuple):  # Both point and udl  
                plt.text(pos, 0.1, f'Point Load: {load[0]} kN\nUDL: {load[1]} kN/m', ha='center', va='bottom', fontsize=10)  
            else:  
                plt.text(pos, 0.1, f'Load: {load} kN', ha='center', va='bottom', fontsize=10)  

        plt.title('Load Positions on Beam')  
        plt.ylim(-0.5, 1)  
        plt.axis('off')  
        plt.show()  


def main():  
    num_spans = int(input("Enter the number of spans (1-10): "))  
    
    lengths = []  
    loads = []  
    load_types = []  
    span_types = []  # To hold span types (cantilever/simply supported)  

    for i in range(num_spans):  
        length = float(input(f"Enter length of span {i + 1} (in meters): "))  
        lengths.append(length)  

        span_type = input(f"Enter the span type for span {i + 1} (simple/cantilever): ").strip().lower()  
        while span_type not in ['simple', 'cantilever']:  
            span_type = input("Invalid input. Please enter 'simple' or 'cantilever': ").strip().lower()  
        span_types.append(span_type)  

        load_type = input(f"Enter load type for span {i + 1} (point/udl/both): ").strip().lower()  
        while load_type not in ['point', 'udl', 'both']:  
            load_type = input("Invalid input. Please enter 'point', 'udl', or 'both': ")

    # Create Moment Distribution object and perform calculations  
    beam = MomentDistribution(lengths, load_types, loads,span_types)  
    beam.calculate_fixed_end_moments()  
    beam.calculate_stiffness_factors()  
    beam.distribute_moments()  
    beam.display_results()  
    beam.plot_diagrams()  
    beam.plot_loads()  

if __name__ == "__main__":  
    main()