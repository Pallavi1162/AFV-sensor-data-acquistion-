import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np

# Generate 100 data points
np.random.seed(0)
L = np.linspace(-2, 2.2, 100)
C = 0.5 * L**2 + 0.2 * np.random.randn(100)
Tlt = 2 * L + 0.3 * np.sin(L * 3) + 0.3 * np.random.randn(100)
Speed = 25 + (L + 2) * 4 + 2 * np.random.randn(100)

# Main window setup
root = tk.Tk()
root.title("STUDY OF AVF SENSORS AND DEVELOPMENT OF GUI FOR SENSOR DATA ACQUISITION")
root.geometry("1000x700")
root.configure(bg="white")

# Title label
title = tk.Label(root,
                 text="STUDY OF AVF SENSORS AND DEVELOPMENT OF GUI FOR SENSOR DATA ACQUISITION",
                 font=("Arial", 16, "bold"),
                 wraplength=900,
                 bg="white")
title.pack(pady=10)

# Frame to display graphs
graph_frame = tk.Frame(root, bg="white")
graph_frame.pack(pady=10)

# Function to plot individual sensor graphs
def plot_graph(graph_id):
    fig, ax = plt.subplots(figsize=(5, 4), dpi=100)

    if graph_id == 1:
        ax.plot(L, C, marker='o', linestyle='-', markersize=3)
        ax.set_title("MET SENSOR (L vs C)")
        ax.set_xlabel("L")
        ax.set_ylabel("C")
    elif graph_id == 2:
        ax.bar(L[:20], Tlt[:20], width=0.1)  # Showing first 20 for clarity
        ax.set_title("CT SENSOR (L vs Tlt)")
        ax.set_xlabel("L")
        ax.set_ylabel("Tlt")
    elif graph_id == 3:
        ax.scatter(Tlt, C, s=20)
        ax.set_title("TILT SENSOR (Tlt vs C)")
        ax.set_xlabel("Tlt")
        ax.set_ylabel("C")
    elif graph_id == 4:
        labels = [f"Point {i+1}" for i in range(6)]
        ax.pie(Speed[:6], labels=labels, autopct='%1.1f%%')
        ax.set_title("OWN SPEED SENSOR (Speed)")

    # Clear previous graph
    for widget in graph_frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=graph_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()

# Frame to hold side buttons
button_row = tk.Frame(root, bg="white")
button_row.pack()

# Left-side buttons
left_buttons = tk.Frame(button_row, bg="white")
left_buttons.pack(side="left", padx=40)

tk.Button(left_buttons, text="MET SENSOR", width=20, command=lambda: plot_graph(1)).pack(pady=10)
tk.Button(left_buttons, text="CT SENSOR", width=20, command=lambda: plot_graph(2)).pack(pady=10)

# Right-side buttons
right_buttons = tk.Frame(button_row, bg="white")
right_buttons.pack(side="right", padx=40)

tk.Button(right_buttons, text="TILT SENSOR", width=20, command=lambda: plot_graph(3)).pack(pady=10)
tk.Button(right_buttons, text="OWN SPEED SENSOR", width=20, command=lambda: plot_graph(4)).pack(pady=10)

# Function to show all graphs in a single view
def show_all_graphs():
    fig, axs = plt.subplots(2, 2, figsize=(10, 8), dpi=100)

    axs[0, 0].plot(L, C, marker='o', linestyle='-', markersize=2)
    axs[0, 0].set_title("MET SENSOR")
    axs[0, 0].set_xlabel("L")
    axs[0, 0].set_ylabel("C")

    axs[0, 1].bar(L[:20], Tlt[:20], width=0.1)
    axs[0, 1].set_title("CT SENSOR")
    axs[0, 1].set_xlabel("L")
    axs[0, 1].set_ylabel("Tlt")

    axs[1, 0].scatter(Tlt, C, s=15)
    axs[1, 0].set_title("TILT SENSOR")
    axs[1, 0].set_xlabel("Tlt")
    axs[1, 0].set_ylabel("C")

    labels = [f"Point {i+1}" for i in range(6)]
    axs[1, 1].pie(Speed[:6], labels=labels, autopct='%1.1f%%')
    axs[1, 1].set_title("OWN SPEED SENSOR")

    # Clear previous graph
    for widget in graph_frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=graph_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()

# Show All Graphs button
show_all_btn = tk.Button(root,
                         text="Show All Graphs",
                         font=("Arial", 12),
                         bg="#5cb85c",
                         fg="white",
                         command=show_all_graphs)
show_all_btn.pack(pady=20)

root.mainloop()
