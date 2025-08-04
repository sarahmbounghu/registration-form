import tkinter as tk
from tkinter import messagebox
import csv
import os

# Function to save data
def save_to_csv():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address = address_entry.get("1.0", tk.END).strip()

    if not (name and email and phone and address):
        messagebox.showerror("Input Error", "Please fill out all fields.")
        return

    file_exists = os.path.isfile("registration_data.csv")

    with open("registration_data.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Full Name", "Email", "Phone", "Address"])  # header
        writer.writerow([name, email, phone, address])

    messagebox.showinfo("Success", "Registration saved successfully!")

    # Clear the form
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_entry.delete("1.0", tk.END)

# Set up the GUI
root = tk.Tk()
root.title("User Registration Form")
root.geometry("400x400")

tk.Label(root, text="Full Name").pack(pady=5)
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Email").pack(pady=5)
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Phone").pack(pady=5)
phone_entry = tk.Entry(root, width=40)
phone_entry.pack()

tk.Label(root, text="Address").pack(pady=5)
address_entry = tk.Text(root, width=30, height=4)
address_entry.pack()

submit_btn = tk.Button(root, text="Submit", command=save_to_csv)
submit_btn.pack(pady=20)

root.mainloop()
