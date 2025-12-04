import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk

def draw_cross_section(width, height, rebar_positions):
    fig, ax = plt.subplots()
    # Draw the concrete beam
    beam = patches.Rectangle((0, 0), width, height, edgecolor='black', facecolor='lightgrey')
    ax.add_patch(beam)
    
    # Draw rebar positions
    for pos in rebar_positions:
        rebar = patches.Circle(pos, 0.05, edgecolor='black', facecolor='red')
        ax.add_patch(rebar)

    ax.set_xlim(-1, width + 1)
    ax.set_ylim(-1, height + 1)
    ax.set_aspect('equal', 'box')
    ax.set_title("Cross-Section of Reinforced Concrete Beam")
    ax.set_xlabel("Width (m)")
    ax.set_ylabel("Height (m)")
    ax.grid(True)
    return fig

def draw_plan_view(length, width, rebar_positions):
    fig, ax = plt.subplots()
    # Draw the concrete beam
    beam = patches.Rectangle((0, 0), length, width, edgecolor='black', facecolor='lightgrey')
    ax.add_patch(beam)
    
    # Draw rebar positions
    for pos in rebar_positions:
        rebar = patches.Circle(pos, 0.05, edgecolor='black', facecolor='red')
        ax.add_patch(rebar)

    ax.set_xlim(-1, length + 1)
    ax.set_ylim(-1, width + 1)
    ax.set_aspect('equal', 'box')
    ax.set_title("Plan View of Reinforced Concrete Beam")
    ax.set_xlabel("Length (m)")
    ax.set_ylabel("Width (m)")
    ax.grid(True)
    return fig

def show_plots():
    width = 0.3  # Cross-section width (m)
    height = 0.5  # Cross-section height (m)
    length = 5.0  # Length of the beam (m)
    rebar_positions_cross_section = [(0.1, 0.1), (0.2, 0.4)]  # Example rebar positions in cross-section (x, y)
    rebar_positions_plan_view = [(1.0, 0.2), (3.0, 0.2)]  # Example rebar positions in plan view (x, y)

    fig1 = draw_cross_section(width, height, rebar_positions_cross_section)
    fig2 = draw_plan_view(length, width, rebar_positions_plan_view)

    # Create the Tkinter window
    root = tk.Tk()
    root.title("Beam Design")

    # Create a Matplotlib canvas and add it to Tkinter
    canvas1 = FigureCanvasTkAgg(fig1, master=root)
    canvas1.draw()
    canvas1.get_tk_widget().pack(side=tk.LEFT, fill=tk.BOTH, expand=1)

    canvas2 = FigureCanvasTkAgg(fig2, master=root)
    canvas2.draw()
    canvas2.get_tk_widget().pack(side=tk.RIGHT, fill=tk.BOTH, expand=1)

    tk.mainloop()

# Run the Tkinter application
show_plots()


