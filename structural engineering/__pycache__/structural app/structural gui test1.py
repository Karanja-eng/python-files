import tkinter as tk
from tkinter import ttk


class structuralconcreteDesignApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CIMP Demo 1")
        self.geometry("800x600")

        self.create_widgets()

    def create_widgets(self):
        self.tab_control= ttk.Notebook(self)

        self.slabs_tab = ttk.Frame(self.tab_control)
        self.columns_tab = ttk.Frame(self.tab_control)
        self.beams_tab = ttk.Frame(self.tab_control)
        self.foundation_tab = ttk.Frame(self.tab_control)
        self.stairs_tab = ttk.Frame(self.tab_control)
        self.retaining_wall_tab = ttk.Frame(self.tab_control)

        self.tab_control.add(self.slabs_tab, text = 'Slabs')
        self.tab_control.add(self.columns_tab, text = 'Columns')
        self.tab_control.add(self.beams_tab, text = 'Beams')
        self.tab_control.add(self.foundation_tab, text = 'Foundations')
        self.tab_control.add(self.stairs_tab, text = 'stairs')
        self.tab_control.add(self.retaining_wall_tab, text = 'Retaining Walls')
        self.tab_control.pack(expand = 1, fill = 'both')

        self.create_slabs_tab()
        self.create_columns_tab()
        self.create_beams_tab()
        self.create_foundations_tab()
        self.create_stairs_tab()
        self.create_retaining_wall_tab()
        

    def create_slabs_tab(self):
        tk.Label(self.slabs_tab, text = 'Slabs Design').pack()

        tk.Label(self.slabs_tab, text='Length (m):').pack()
        self.slab_length = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_length).pack()
        
        tk.Label(self.slabs_tab, text='Width (m):').pack()
        self.slab_width = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_width).pack()

        tk.Label(self.slabs_tab, text='Finishes (KnM):').pack()
        self.slab_finishes = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_finishes).pack() 

        tk.Label(self.slabs_tab, text='Imposed load (KnM):').pack()
        self.slab_QK = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_QK).pack()

        tk.Label(self.slabs_tab, text='Cube Strength Concrete (Nmm):').pack()
        self.slab_fcu = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_fcu).pack()

        tk.Label(self.slabs_tab, text='Steel Strength (Nmm):').pack()
        self.slab_fy = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_fy).pack()
        
        tk.Label(self.slabs_tab, text='Main Steel Diameter(mm):').pack()
        self.slab_main = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_main).pack()
        
        tk.Label(self.slabs_tab, text='Secondary Steel (mm):').pack()
        self.slab_secondary = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_secondary).pack()
        
        tk.Label(self.slabs_tab, text='Reinforcement Cover (mm):').pack()
        self.slab_cover = tk.DoubleVar()
        tk.Entry(self.slabs_tab, textvariable=self.slab_cover).pack()
        
        tk.Button(self.slabs_tab, text = 'Calculate',
                  command = self.calculate_slab).pack()
        self.slab_result = tk.Label(self.slabs_tab,text="")
        self.slab_result.pack()
        
    def create_columns_tab(self):
        tk.Label(self.columns_tab, text='Columns Design').pack()

        tk.Label(self.columns_tab, text='Axial Load (Kn):').pack()
        self.column_load = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_load).pack()
        
        tk.Label(self.columns_tab, text='Steel Strength (Nmm):').pack()
        self.column_fy = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_fy).pack()

        tk.Label(self.columns_tab, text='Concrete Cube Strength:').pack()
        self.column_fcu = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_fcu).pack()

        tk.Label(self.columns_tab, text='Percentage Area (%):').pack()
        self.column_per_area = tk.DoubleVar()
        tk.Entry(self.columns_tab, textvariable=self.column_per_area).pack()

        tk.Button(self.columns_tab, text = 'Calculate',
                  command = self.calculate_column).pack()
        self.column_result = tk.Label(self.columns_tab,text="")
        self.column_result.pack()

    def create_beams_tab(self):
        tk.Label(self.beams_tab, text='Beam Design')

        tk.Label(self.beams_tab, text='Length (m):').pack()
        self.beam_length = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_length).pack()
        
        tk.Label(self.beams_tab, text='Beam Depth (mm):').pack()
        self.beam_depth = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_depth).pack()

        tk.Label(self.beams_tab, text='Beam Width (mm):').pack()
        self.beam_width = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_width).pack()
        
        tk.Label(self.beams_tab, text='Main Steel Strenghth (Nmm):').pack()
        self.beam_fy = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_fy).pack()

        tk.Label(self.beams_tab, text='Concrete Cube Stregth (Nmm):').pack()
        self.beam_fcu = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_fcu).pack()

        tk.Label(self.beams_tab, text='Stirrups Steel Strength (Nm):').pack()
        self.beam_fyv = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_fyv).pack()

        tk.Label(self.beams_tab, text='Concrete Cover (mm):').pack()
        self.beam_cover = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_cover).pack()

        tk.Label(self.beams_tab, text='Compression Steel Diameter (mm):').pack()
        self.beam_C_d = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_C_d).pack()

        tk.Label(self.beams_tab, text='Tensional Steel Diameter (mm):').pack()
        self.beam_t_s = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_t_s).pack()
        
        tk.Label(self.beams_tab, text='Stirrups Diameter (m):').pack()
        self.beam_st_d = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_st_d).pack()
        
        tk.Label(self.beams_tab, text='Dead Load (Kn):').pack()
        self.beam_dead = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_dead).pack()

        tk.Label(self.beams_tab, text='Live Load (Kn):').pack()
        self.beam_live = tk.DoubleVar()
        tk.Entry(self.beams_tab, textvariable=self.beam_live).pack()
        
        tk.Button(self.beams_tab, text = 'Calculate',
                  command = self.calculate_beam).pack()
        self.beam_result = tk.Label(self.beams_tab,text="")
        self.beam_result.pack()

    def create_foundations_tab(self):
        tk.Label(self.foundation_tab, text='Foundation Design').pack()

        tk.Label(self.foundation_tab, text='Dead Load (Kn):').pack()
        self.foundation_dead = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_dead).pack()

        tk.Label(self.foundation_tab, text='Live Load (Kn):').pack()
        self.foundation_live = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_live).pack()
   
        tk.Label(self.foundation_tab, text='Soil Bearing Capacity (Kn/m):').pack()
        self.foundation_bearing = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_bearing).pack()

        tk.Label(self.foundation_tab, text='Pad Depth (mm):').pack()
        self.foundation_depth = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_depth).pack()

        tk.Label(self.foundation_tab, text='Column Side Length(mm):').pack()
        self.foundation_S_c = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_S_c).pack()

        tk.Label(self.foundation_tab, text='Steel Diameter (mm):').pack()
        self.foundation_S_D = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_S_D).pack()

        tk.Label(self.foundation_tab, text='Concrete Cover (mm):').pack()
        self.foundation_cover = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_cover).pack()

        tk.Label(self.foundation_tab, text='Concrete Cube Strength (Nmm):').pack()
        self.foundation_fcu = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_fcu).pack()

        tk.Label(self.foundation_tab, text='Steel Strength (Nmm):').pack()
        self.foundation_fy = tk.DoubleVar()
        tk.Entry(self.foundation_tab, textvariable=self.foundation_fy).pack()

        tk.Button(self.foundation_tab, text = 'Calculate',
                  command = self.calculate_foundation).pack()
        self.foundation_result = tk.Label(self.foundation_tab,text="")
        self.foundation_result.pack()

    def create_stairs_tab(self):
        tk.Label(self.stairs_tab, text ='Design Stairs').pack()

        tk.Label(self.stairs_tab, text='Concrete Cube Strength (Nmm):').pack()
        self.stairs_fcu = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_fcu).pack()
        
        tk.Label(self.stairs_tab, text='Steel Strength (Nmm):').pack()
        self.stairs_fy = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_fy).pack()

        tk.Label(self.stairs_tab, text='Weight Finishes (Kn):').pack()
        self.stairs_finishes = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_finishes).pack()
        
        tk.Label(self.stairs_tab, text='Imposed Load (Kn):').pack()
        self.stairs_Qk = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_Qk).pack()
        
        tk.Label(self.stairs_tab, text='Tread (mm):').pack()
        self.stairs_tr = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_tr).pack()
        
        tk.Label(self.stairs_tab, text='Riser (mm):').pack()
        self.stairs_ris = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_ris).pack()
        
        tk.Label(self.stairs_tab, text='Waist (mm):').pack()
        self.stairs_wst = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_wst).pack()
        
        tk.Label(self.stairs_tab, text='Concrete Cover (mm):').pack()
        self.stairs_cover = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_cover).pack()
        
        tk.Label(self.stairs_tab, text='Length (M):').pack()
        self.stairs_length = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_length).pack()

        tk.Label(self.stairs_tab, text='Steel Diameter (mm):').pack()
        self.stairs_s_d = tk.DoubleVar()
        tk.Entry(self.stairs_tab, textvariable=self.stairs_s_d).pack()

        tk.Button(self.stairs_tab, text = 'Calculate',
                  command = self.calculate_stairs).pack()
        self.stairs_result = tk.Label(self.stairs_tab,text="")
        self.stairs_result.pack()

    def create_retaining_wall_tab(self):
        tk.Label(self.retaining_wall_tab, text="Design Retaining Wall").pack()

        tk.Label(self.retaining_wall_tab, text='Unit Weight Soil (KnM^-3):').pack()
        self.retaining_U_w_s = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_U_w_s).pack()

        tk.Label(self.retaining_wall_tab, text='Internal Angle Of Friction (^o):').pack()
        self.retaining_theta = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_theta).pack()
        
        tk.Label(self.retaining_wall_tab, text='Soil Bearing Pressure (KnM^-2):').pack()
        self.retaining_bearing_p = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_bearing_p).pack()
        
        tk.Label(self.retaining_wall_tab, text='Coefficient Of Friction:').pack()
        self.retaining_U = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_U).pack()
        
        tk.Label(self.retaining_wall_tab, text='Unit Weight Concrete (KnM^-3):').pack()
        self.retaining_U_w_c = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_U_w_c).pack()
        
        tk.Label(self.retaining_wall_tab, text='Concrete Cube Strength (Nmm):').pack()
        self.retaining_fcu = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_fcu).pack()
        
        tk.Label(self.retaining_wall_tab, text='Steel Stength (Nmm):').pack()
        self.retaining_fy = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_fy).pack()
        
        tk.Label(self.retaining_wall_tab, text='Wall Concrete Cover (mm):').pack()
        self.retaining_wall_c = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_wall_c).pack()
        
        tk.Label(self.retaining_wall_tab, text='Base Concrete Cover (mm):').pack()
        self.retaining_base_c = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_base_c).pack()
        
        tk.Label(self.retaining_wall_tab, text='Height Of Wall (M):').pack()
        self.retaining_h = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_h).pack()
        
        tk.Label(self.retaining_wall_tab, text='Breadth Of Wall (M):').pack()
        self.retaining_b_w = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_b_w).pack()
        
        tk.Label(self.retaining_wall_tab, text='Height Of Base (M):').pack()
        self.retaining_hb = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_hb).pack()
        
        
        tk.Label(self.retaining_wall_tab, text='Breadth Of Heel (M):').pack()
        self.retaining_bs = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_bs).pack()
        
        tk.Label(self.retaining_wall_tab, text='Breadth Of Toe (KnM^-3):').pack()
        self.retaining_bah = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_bah).pack()
        
        tk.Label(self.retaining_wall_tab, text='Main Steel Diameter (mm):').pack()
        self.retaining_main_s = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_main_s).pack()
        
        tk.Label(self.retaining_wall_tab, text='Secondary Steel (KnM^-3):').pack()
        self.retaining_secondary = tk.DoubleVar()
        tk.Entry(self.retaining_wall_tab, textvariable=self.retaining_secondary).pack()
        
        
        tk.Button(self.retaining_wall_tab, text = 'Calculate',
                  command = self.calculate_retaining_wall).pack()
        self.retaining_wall_result = tk.Label(self.retaining_wall_tab,text="")
        self.retaining_wall_result.pack()
    
    def calculate_slab(self):
        Ly = self.slab_length.get()
        Lx = self.slab_width.get()
        finishes = self.slab_finishes.get()
        Qk = self.slab_QK.get()
        fcu = self.slab_fcu.get()
        fy = self.slab_fy.get()
        main = self.slab_main.get()
        secondary = self.slab_secondary.get()
        cover = self.slab_cover.get()

    def calculate_column(self):
        N = self.column_load.get()
        fy = self.column_fy.get()
        fcu = self.column_fcu.get()
        percentage_area = self.column_per_area.get()
    
    def calculate_beam(self):
        L = self.beam_length.get()
        h = self.beam_depth.get()
        b = self.beam_width.get()
        fcu = self.beam_fcu.get()
        fy = self.beam_fy.get()
        fyv = self.beam_fyv.get()
        cover = self.beam_cover.get()
        comp = self.beam_c_d.get()
        tens = self.beam_t_s.get()
        link = self.beam_st_d.get()
        Gk = self.beam_dead.get()
        Qk = self.beam_live.get()

    def calculate_foundation(self):
        GK = self.foundation_dead.get()
        QK = self.foundation_live.get()
        B_capacity = self.foundation_bearing.get()
        h = self.foundation_depth.get()
        S_c = self.foundation_S_c.get()
        b_D = self.foundation_S_D.get()
        c = self.foundation_cover.get()
        fcu = self.foundation_fcu.get()
        fy = self. foundation_fy.get()
    
    def calculate_stairs(self):
        fcu = self.stairs_fcu.get()
        fy = self.stairs_fy.fet()
        finishes = self.stairs_finishes.get()
        Qk = self.stairs_Qk.get()
        th = self.stairs_tr.get()
        ris = self.stairs_ris.get()
        wst = self.stairs_wst.get()
        cvr = self.stairs_cover.get()
        L = self.stairs_length.get()
        bar = self.stairs_s_d.get()
    
    def calculate_retaining_wall(self):
        Uws = self.retaining_U_w_s.get()
        thete = self.retaining_theta.get()
        BearingP = self.retaining_bearing_p.get()
        u = self.retaining_U.get()
        Uwc = self.retaining_U_w_c.get()
        fcu = self.retaining_fcu.get()
        fy = self.retaining_fy.get()
        C_wall = self.retaining_wall_c.get()
        C_base = self.retaining_base_c.get()
        bw = self.retaining_b_w.get()
        h = self.retaining_h.get()
        hb =self.retaining_hb.get()
        bs = self.retaining_bs.get()
        bah = self.retaining_bah.get()
        wall_primary = self.retaining_main_s.get()
        wall_secondary = self.retaining_secondary.get()

    
if __name__ == '__main__':
    app = structuralconcreteDesignApp()
    app.mainloop()