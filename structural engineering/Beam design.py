import tkinter as tk
from tkinter import ttk
import math 

def calculate_reinforcement( height,weight, cover,length, breadth,bar_diameter):
    f_y = 460
    f_cu = 35
    wd = 1.5 * weight
    d = height - cover - bar_diameter
    M_Rd = (wd * length**2) / 8
    z = 0.9 *d
    A_s = M_Rd / (0.87 * f_y * z)
    A_s_min = max(0.26 * (f_cu / f_y) *  *d, 0.0013 * breadth *d)
    A_s_max = 0.04 * breadth *d
    if A_s < A_s_min:
        A_s = A_s_min
    elif A_s > A_s_max:
        print('Warning ! Required reinforcement area exceeds maximum limit ! ')
    bar_area = math.pi * (bar_diameter / 2)**2
    num_bars = math.ceil(A_s / bar_area)

    #basic reiforcement calculation
    #  
    num_bars = 2 
    return num_bars 

def draw_beam_cross_section(canvas, width, height, cover, bar_diameter ):
    #clear the canvas
    canvas.delete('all')
    #convert dimesnsions from pixels to usr -defined units for realistic drawing
    x1 = 50
    y1 = 50
    x2 = x1 + width
    y2 = y1 + height

    #Draw the beam rectangle 
    canvas.create_rectangle(x1, y1, x2, y2, outline = 'black', fill = 'lightgray')

    #Draw the cover area
    cover_x1 = x1 + cover
    cover_y1 = y1 + cover  
    cover_x2 = x2 + cover
    cover_y2 = y2 - cover 
    canvas.create_rectangle(cover_x1, cover_y1, cover_x2, cover_y2,
                            outline = 'black', fill= 'white')
    #draw the bars assuming 2 bars placed centrally 
    num_bars= calculate_reinforcement(width,height,cover, bar_diameter)
    bar_radius = bar_diameter / 2
    bar_spacing = (width - 2 * cover) / (num_bars + 1)
    for i in range (num_bars):
        x = x1 + cover + (i + 1) * bar_spacing 
        y = y2 - cover 
        canvas.create_oval(x - bar_radius, y - bar_radius, x + bar_radius, y + bar_radius, outline = 'black', fill = 'black')

def update_canvas():
    try:
        breadth = float(entry_breadth.get())
        height = float(entry_height.get())
        cover = float(entry_cover.get())
        bar_diameter = float(entry_bar_diameter.get())

        draw_beam_cross_section(canvas,breadth, height, cover, bar_diameter)
    except ValueError:
        tk.messagebox.showerror('Input Error', 'Please enter valid numerical values.')

def main():
    global canvas, entry_breadth, entry_height, entry_cover, entry_bar_diameter,entry_weight,entry_length

    #create the main window 
    root = tk.Tk()
    root.title('Beam Design and Cross_Section')

    #create and pack the canvas 
    canvas = tk.Canvas(root, width=600, height=400, bg='white')
    canvas.pack()

    #create input labels and fields 
    frame_inputs = tk.Frame(root)
    frame_inputs.pack(pady=10)

    tk.Label(frame_inputs, text='Beam breadth (mm):').grid(row=0, column = 0, padx= 5,
                                                         pady = 5)
    entry_breadth = tk.Entry(frame_inputs)
    entry_breadth.grid(row = 0, column = 1, padx = 5, pady = 5)

    tk.Label(frame_inputs, text='Beam Height (mm):').grid(row=1, column = 0, padx= 5,
                                                         pady = 5)
    entry_height = tk.Entry(frame_inputs)
    entry_height.grid(row = 1, column = 1, padx = 5, pady = 5)

    
    tk.Label(frame_inputs, text='Cover (mm):').grid(row=2, column = 0, padx= 5,
                                                         pady = 5)
    entry_cover = tk.Entry(frame_inputs)
    entry_cover.grid(row = 2, column = 1, padx = 5, pady = 5)

    tk.Label(frame_inputs, text='Bar Diameter (mm):').grid(row=3, column = 0, padx= 5,
                                                         pady = 5)
    entry_bar_diameter = tk.Entry(frame_inputs)
    entry_bar_diameter.grid(row = 3, column = 1, padx = 5, pady = 5)
    
    tk.Label(frame_inputs, text='length (mm):').grid(row=4, column = 0, padx= 5,
                                                         pady = 5)
   
    entry_length = tk.Entry(frame_inputs)
    entry_length.grid(row = 4, column = 1, padx = 5, pady = 5)
    tk.Label(frame_inputs, text='weight (kn):').grid(row=5, column = 0, padx= 5,
                                                         pady = 5)
    entry_weight = tk.Entry(frame_inputs)
    entry_weight.grid(row = 5, column = 1, padx = 5, pady = 5)

    
    

    #create update Button 
    btn_update = tk.Button(root, text='update Beam design', command = update_canvas)
    btn_update.pack(pady=10)

    root.mainloop()
if __name__ == '__main__':
    main()





