import tkinter as tk
from tkinter import messagebox
import time
import math


database = {
    "users": {}, 
    "journeys": {}  
}

class DistanceCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Distance Calculator")
        self.current_user = None
        self.start_time = None

        self.login_screen()

    def login_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="Login", font=("Arial", 20)).pack(pady=10)
        
        tk.Label(self.root, text="Email:").pack()
        self.email_entry = tk.Entry(self.root)
        self.email_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Login", command=self.login).pack(pady=5)
        tk.Button(self.root, text="Register", command=self.register_screen).pack(pady=5)

    def register_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="Register", font=("Arial", 20)).pack(pady=10)

        tk.Label(self.root, text="Username:").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Email:").pack()
        self.email_entry = tk.Entry(self.root)
        self.email_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Register", command=self.register).pack(pady=5)
        tk.Button(self.root, text="Back to Login", command=self.login_screen).pack(pady=15)

    def user_dashboard(self):
        self.clear_screen()

        tk.Label(self.root, text=f"Welcome, {self.current_user['username']}", font=("Arial", 20)).pack(pady=10)

        tk.Button(self.root, text="Start Journey", command=self.start_journey).pack(pady=5)
        tk.Button(self.root, text="End Journey", command=self.end_journey).pack(pady=5)
        tk.Button(self.root, text="View Journeys", command=self.view_journeys).pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.logout).pack(pady=5)

    def admin_dashboard(self):
        self.clear_screen()

        tk.Label(self.root, text="Admin Dashboard", font=("Arial", 20)).pack(pady=10)

        tk.Button(self.root, text="View All Users", command=self.view_all_users).pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.logout).pack(pady=5)

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()

        if email in database["users"] and database["users"][email]["password"] == password:
            self.current_user = database["users"][email]
            if self.current_user["role"] == "admin":
                self.admin_dashboard()
            else:
                self.user_dashboard()
        else:
            messagebox.showerror("Error", "Invalid email or password")

    def register(self):
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()

        if email in database["users"]:
            messagebox.showerror("Error", "Email already exists")
        else:
            role = "user" if email != "admin@admin.com" else "admin"
            database["users"][email] = {"username": username, "password": password, "role": role}
            database["journeys"][email] = []
            messagebox.showinfo("Success", "Registration successful")
            self.login_screen()

    def start_journey(self):
        if self.start_time:
            messagebox.showwarning("Warning", "Journey already started")
        else:
            self.start_time = time.time()
            messagebox.showinfo("Info", "Journey started")

    def end_journey(self):
        if not self.start_time:
            messagebox.showwarning("Warning", "No journey started")
        else:
            end_time = time.time()
            duration = end_time - self.start_time
            distance = round((duration / 3600) * 5, 2)  
            email = self.current_user["username"]
            database["journeys"][email].append({"start_time": time.ctime(self.start_time), "end_time": time.ctime(end_time), "distance": distance})

            self.start_time = None
            messagebox.showinfo("Journey", f"Distance covered: {distance} km")

    def view_journeys(self):
        if self.current_user["username"] not in database["journeys"] or not database["journeys"][self.current_user["username"]]:
            messagebox.showinfo("Journeys", "No journeys found")
        else:
            journeys = database["journeys"][self.current_user["username"]]
            journey_details = "\n".join([f"Start: {j['start_time']}, End: {j['end_time']}, Distance: {j['distance']} km" for j in journeys])
            messagebox.showinfo("Journeys", journey_details)

    def view_all_users(self):
        if not database["users"]:
            messagebox.showinfo("Users", "No users found")
        else:
            user_details = "\n".join([f"Username: {u['username']}, Email: {email}, Role: {u['role']}" for email, u in database["users"].items()])
            messagebox.showinfo("All Users", user_details)

    def logout(self):
        self.current_user = None
        self.start_time = None
        self.login_screen()

if __name__ == "__main__":
    root = tk.Tk()
    app = DistanceCalculatorApp(root)
    root.mainloop()
