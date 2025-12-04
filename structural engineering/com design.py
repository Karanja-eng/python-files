import tkinter as tk 
from tkinter import ttk

def design_slab (length,width, load):
    #design parameters
    fck = 30 #(Mpa)
    fyd = 500 #(Mpa)
    b = width #(m)
    l = length #(m)
    w = load #(KN/m*2)

    #assumptions
    gamma_c = 1.5 # partial safety factor of concrete
    gamma_s = 1.15 # partial safety factor for steel

    #Basic design parameters
    depth =0.2 #assumed effective depth of slab
    rho = 0.01 #reinforcement ration assumed
    #Design checks
    moment = (w * 1**2) / 8 #max bending moment for simply supported beam in(KNm)
    area_of_steel = (moment * 1e6) / (0.87 * fyd * depth) 
    #Reinforcement area (mm^2)
    return depth, area_of_steel

def design_beam(length, width, depth, load):
    #simplified design parameters 
    fck = 30 #Mpa
    fyd = 500 #Mpa
    b = width #m
    d = depth #m
    l = length #m
    w = load #m

    #assumptions
    gamma_c = 1.5 
    gamma_s = 1.15
    moment = (w * 1 **2)/ 8 
    area_of_steel = (moment * 1e6) / (0.87 * fyd * d)
    return area_of_steel

def design_column(b,h, load):
    fck = 30 #Mpa
    fyd = 500 #Mpa
    A_c = b * h
    A_c_mm2 = A_c * 1e6

    #assumptions
    gamma_c = 1.5 
    gamma_s = 1.15
    N_ed = load * 1e3 
    N_rd = 0.5 * fck * A_c_mm2 / gamma_c
    return N_rd, N_ed

class ConcretedesignApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Concrete Design Application")
        self.geometry("800x600")

        self.create_widgets()
    
    def create_widgets(self):
        #Tab control
        self.tab_control = ttk.Notebook(self)

        self.slabs_tab = ttk.Frame(self.tab_control)
        self.beams_tab = ttk.Frame(self.tab_control)
        self.columns_tab = ttk.Frame(self.tab_control)

        self.tab_control.add(self.slabs_tab, text = 'Slabs')
        self.tab_control.add(self.beams_tab, text = 'Beams')
        self.tab_control.add(self.columns_tab, text = 'Columns')
        self.tab_control.pack(expand=1,fill='both')

        #slabs Tab
        self.create_slabs_tab()
        #Beams tab
        self.create_beams_tab()
        #columns tab
        self.create_columns_tab()

    def create_slabs_tab(self):
        tk.Label(self.slabs_tab, text='Slabs Design').pack()

        tk.Label(self.slabs_tab, text = 'Length (m):').pack()
        self.slab_length = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_length).pack()

        tk.Label(self.slabs_tab,text="Width (m):").pack()
        self.slab_width = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_width).pack()

        tk.Label(self.slabs_tab, text="Load (KN/m^2):").pack()
        self.slab_load = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_load).pack()

        tk.Button(self.slabs_tab, text = 'Calculate',
                  command = self.calculate_slab).pack()
        self.slab_result = tk.Label(self.slabs_tab,text="")
        self.slab_result.pack()
    
    def create_beams_tab(self):
        tk.Label(self.beams_tab, text='Beam Design').pack()

        tk.Label(self.beams_tab, text = 'Length (m):').pack()
        self.beam_length = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_length).pack()

        
        tk.Label(self.beams_tab,text="Width (m):").pack()
        self.beam_width = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_width).pack()

        
        tk.Label(self.beams_tab,text="Depth (m):").pack()
        self.beam_depth = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_depth).pack()

        tk.Label(self.beams_tab,text="Load (KN/m^2):").pack()
        self.beam_load = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_load).pack()

        tk.Button(self.beams_tab, text = 'Calculate',
                  command = self.calculate_beam).pack()
        self.beam_result = tk.Label(self.beams_tab,text="")
        self.beam_result.pack()

    def create_columns_tab(self):

        tk.Label(self.columns_tab, text='Column Design').pack()

        tk.Label(self.columns_tab, text = 'Width (m):').pack()
        self.column_width = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_width).pack()

        
        tk.Label(self.columns_tab,text="Height (m):").pack()
        self.column_height = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_height).pack()

        tk.Label(self.columns_tab,text="Load (KN):").pack()
        self.column_load = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_load).pack()

        
        

    
    def calculate_slab(self):
        length = self.slab_length.get()
        width = self.slab_width.get()
        
        load = self.slab_load.get()
        depth,area_of_steel= design_slab(length,width,load)
        area_of_steel = design_slab(length, width, load)
        self.slab_result.config(text=f'Effective depth: {depth} m\nRequired steel Area: {area_of_steel} mm^2')

    def calculate_beam(self):
        length = self.beam_length.get()
        width = self.beam_width.get()
        depth = self.beam_depth.get()
        load = self.beam_load.get()
        area_of_steel = design_beam(length, width, depth, load)
        self.beam_result.config(text=f'Required steel Area: {area_of_steel} mm^2')

    def calculate_column(self):
        width = self.column_width.get()
        height = self.column_height.get()
        load = self.column_load.get()
        N_rd, N_ed = design_column(width,height,load)
        self.column_result.config(text=f"Design Axial Load Capacity: {N_rd} N\nApplied load: {N_ed} N")
    


if __name__ == '__main__':
    app = ConcretedesignApp()
    app.mainloop()
