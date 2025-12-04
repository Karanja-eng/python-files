import tkinter as tk
def draw_beam_cros_section(canvas, width,height, cover, bar_diameter):
    #clear the canvas
    canvas.delete('all')

    #Draw the beam rectangle 
    canvas.create_rectangle(50, 50, 50 + width, 50 + height, outline ='black',
                           fill = 'lightgrey')
    #Draw the cover area
    canvas.create_rectangle(50 + cover, 50 + cover, 50 + width - cover, 50 + height - cover, 
                           outline = 'black', fill='white')
    #Draw the bars (assuming 2 bars placed centrally)
    num_bars = 4
    bar_spacing = (width - 2 * cover) / (num_bars + 1)
    bar_radius = bar_diameter / 2
    for i in range (num_bars):
        x = 50 + cover + (i + 1) * bar_spacing
        y = 40 + height - cover 
        canvas.create_oval(x - bar_radius, y - bar_radius, x + bar_radius, y + 
                          bar_radius, outline ='black', fill = 'black')   
    for i in range (num_bars):
        x = 50 + cover + (i + 1) * bar_spacing
        y = 85 
        canvas.create_oval(x - bar_radius, y - bar_radius, x + bar_radius, y + 
                          bar_radius, outline ='black', fill = 'black')   
def main():
    #create the main window 
    root = tk.Tk()
    root.title("Beam Cross-section")
    #Dimensions and parameters
    width = 200 #Beam width in pixels
    height = 300 #Beam height in pixels 
    cover = 25 # cover in pixels 
    bar_diameter = 16 #Bar diameter in pixels 
    #create and pack the canvas 
    canvas = tk.Canvas(root, width = width + 100, height = height + 100, bg = 'white' )
    canvas.pack()

    #Draw the beam cross_section
    draw_beam_cros_section(canvas, width, height, cover, bar_diameter)

    root.mainloop()

if __name__ == '__main__':
    main()