import tkinter as tk
from tkinter import messagebox, Toplevel
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

user_credentials = {}

class DashboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FCC Data Analysis Software")
        self.show_login_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login_page(self):
        self.clear_window()
        self.root.geometry("400x300")
        self.root.configure(bg="white")

        tk.Label(self.root, text="FCC Data Analysis Software", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        tk.Label(self.root, text="Username:", bg="white").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Password:", bg="white").pack(pady=(10, 0))
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Login", font=("Arial", 12), bg="#4285f4", fg="white",
                  command=self.login).pack(pady=10)

        tk.Button(self.root, text="Register", font=("Arial", 10), command=self.show_register_page).pack()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if user_credentials.get(username) == password:
            self.show_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def show_register_page(self):
        self.clear_window()
        self.root.geometry("400x300")
        self.root.configure(bg="white")

        tk.Label(self.root, text="Register New Account", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        tk.Label(self.root, text="New Username:", bg="white").pack()
        self.new_username = tk.Entry(self.root)
        self.new_username.pack()

        tk.Label(self.root, text="New Password:", bg="white").pack()
        self.new_password = tk.Entry(self.root, show="*")
        self.new_password.pack()

        tk.Button(self.root, text="Register", font=("Arial", 12), bg="#5cb85c", fg="white",
                  command=self.register_user).pack(pady=10)

        tk.Button(self.root, text="Back to Login", font=("Arial", 10),
                  command=self.show_login_page).pack()

    def register_user(self):
        username = self.new_username.get()
        password = self.new_password.get()

        if not username or not password:
            messagebox.showwarning("Input Error", "Please fill both fields.")
            return

        if username in user_credentials:
            messagebox.showerror("Error", "Username already exists.")
            return

        user_credentials[username] = password
        messagebox.showinfo("Success", "Registration successful! Please login.")
        self.show_login_page()

    def show_dashboard(self):
        self.clear_window()
        self.root.geometry("1000x700")
        self.root.configure(bg="white")

        tk.Label(self.root, text="STUDY ON AFV SENSORS AND DEVELOPMENT OF GUI FOR SENSOR DATA ACQUISITION",
                 font=("Arial", 20, "bold"), bg="white", wraplength=900, justify="center").pack(pady=20)

        self.graph_frame = tk.Frame(self.root, bg="white")
        self.graph_frame.pack(pady=10)

        center_frame = tk.Frame(self.root, bg="white")
        center_frame.pack(pady=20)

        tk.Button(center_frame, text="MET Sensor", width=25, command=lambda: self.show_sensor_options(1)).grid(row=0, column=0, padx=20, pady=10)
        tk.Button(center_frame, text="CT Sensor", width=25, command=lambda: self.show_sensor_options(2)).grid(row=0, column=1, padx=20, pady=10)
        tk.Button(center_frame, text="TILT Sensor", width=25, command=lambda: self.show_sensor_options(3)).grid(row=1, column=0, padx=20, pady=10)
        tk.Button(center_frame, text="OWN SPEED Sensor", width=25, command=lambda: self.show_sensor_options(4)).grid(row=1, column=1, padx=20, pady=10)

        tk.Button(self.root, text="Show All Graphs", font=("Arial", 12), bg="#5cb85c", fg="white",
                  command=self.show_all_graphs).pack(pady=10)

        tk.Button(self.root, text="Logout", font=("Arial", 12), bg="red", fg="white", width=15,
                  command=self.show_login_page).pack(side="bottom", pady=10)

    def show_sensor_options(self, sensor_id):
        popup = Toplevel(self.root)
        popup.title("Sensor Options")
        popup.geometry("300x200")
        popup.configure(bg="white")

        tk.Label(popup, text="Choose Option", font=("Arial", 14, "bold"), bg="white").pack(pady=20)

        tk.Button(popup, text="Display Sensor Output", width=25,
                  command=lambda: self.display_sensor_data(sensor_id)).pack(pady=10)

        tk.Button(popup, text="Plot Graph", width=25,
                  command=lambda: [popup.destroy(), self.plot_graph(sensor_id)]).pack(pady=5)

    def display_sensor_data(self, sensor_id):
        data = {
            1: "MET Sensor Data: [10, 20, 15, 25]",
            2: "CT Sensor Data: [5, 8, 3]",
            3: "TILT Sensor Data: [2, 4, 3]",
            4: "OWN SPEED Data: [30%, 40%, 30%]"
        }
        messagebox.showinfo("Sensor Data", data.get(sensor_id, "No Data"))

    def plot_graph(self, sensor_id):
        fig, ax = plt.subplots(figsize=(4, 3), dpi=100)

        if sensor_id == 1:
            ax.plot([1, 2, 3, 4], [10, 20, 15, 25], marker='o')
            ax.set_title("MET Sensor - Line Graph")
        elif sensor_id == 2:
            ax.bar([1, 2, 3], [5, 8, 3])
            ax.set_title("CT Sensor - Bar Graph")
        elif sensor_id == 3:
            ax.scatter([1, 2, 3], [2, 4, 3])
            ax.set_title("TILT Sensor - Scatter Plot")
        elif sensor_id == 4:
            ax.pie([30, 40, 30], labels=["A", "B", "C"], autopct='%1.1f%%')
            ax.set_title("OWN SPEED Sensor - Pie Chart")

        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()


    def show_all_graphs(self):
        fig, axs = plt.subplots(2, 2, figsize=(8, 6), dpi=100)

        axs[0, 0].plot([1, 2, 3, 4], [10, 20, 15, 25], marker='o')
        axs[0, 0].set_title("MET Sensor")

        axs[0, 1].bar([1, 2, 3], [5, 8, 3])
        axs[0, 1].set_title("CT Sensor")

        axs[1, 0].scatter([1, 2, 3], [2, 4, 3])
        axs[1, 0].set_title("TILT Sensor")

        axs[1, 1].pie([30, 40, 30], labels=["A", "B", "C"], autopct='%1.1f%%')
        axs[1, 1].set_title("OWN SPEED Sensor")

        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()


if __name__ == "__main__":
    root = tk.Tk()
    app = DashboardApp(root)
    root.mainloop()
