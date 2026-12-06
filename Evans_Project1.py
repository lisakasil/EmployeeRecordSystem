# Import libraries
import tkinter as tk
from tkinter import messagebox

# Employee data
employees = []
selected = None

# Constants
default_department = "Select Department"

# Functions
# Validate employee information
def validate():
    name = entry_name.get().strip()
    department = department_var.get()

    if not name:
        messagebox.showerror("Error", "Please enter an employee name.")
        return False

    if department == default_department:
        messagebox.showerror("Error", "Please select a department.")
        return False

    return True

# Create employee dictionary from inputs
def employee_data():
    return {
        "name": entry_name.get().strip(),
        "department": department_var.get(),
        "status": "Full Time" if status_var.get() else "Part Time"
    }

# Display employee records in a listbox
def display():
    record_listbox.delete(0, "end")

    for employee in employees:
        record_listbox.insert(
            tk.END,
            f"{employee['name']} | "
            f"{employee['department']} | "
            f"{employee['status']}"
        )

# Clear input fields
def clear():
    entry_name.delete(0, tk.END)
    department_var.set(default_department)
    status_var.set(0)

# Add employee
def add_employee():
    if not validate():
        return

    employees.append(employee_data())

    display()
    clear()

    messagebox.showinfo("Success", "Employee added successfully.")

# Load selected employee information
def load_employee(event):
    global selected

    selection = record_listbox.curselection()

    if selection:
        selected = selection[0]
        employee = employees[selected]

        entry_name.delete(0, tk.END)
        entry_name.insert(0, employee["name"])
        department_var.set(employee["department"])
        status_var.set(employee["status"] == "Full Time")

# Edit selected employee
def edit_employee():
    global selected

    if not record_listbox.curselection():
        messagebox.showerror("Selection Error", "Please select an employee to edit.")
        return

    if not validate():
        return

    employees[selected] = employee_data()

    display()
    clear()
    messagebox.showinfo("Success", "Employee record edited successfully.")

# Close program
def exit_program():
    root.destroy()

# Create GUI
# Main Window
root = tk.Tk()
root.title("Employee Record System")
root.geometry("700x600")

# Title
title_label = tk.Label(root, text="Employee Record System", font=("Arial", 16, "bold"),
                       relief="ridge", borderwidth=3, padx=10, pady=5)
title_label.pack(pady=10)

# Employee name
name_label = tk.Label(root, text="Employee Name", relief="groove", borderwidth=2, padx=5, pady=5)
name_label.pack(pady=5)

entry_name = tk.Entry(root, width=40)
entry_name.pack(pady=5)

# Department
department_label = tk.Label(root, text="Department", relief="groove", borderwidth=2, padx=5, pady=5)
department_label.pack(pady=5)

department_var = tk.StringVar(value=default_department)

department_menu = tk.OptionMenu(root, department_var,"Finance","Human Resources","Information Technology", "Marketing", "Operations")
department_menu.pack(pady=5)

# Employment Status
status_label = tk.Label(root, text="Employment Status", relief="groove", borderwidth=2, padx=5, pady=5)
status_label.pack(pady=5)

status_var = tk.IntVar()

status_check = tk.Checkbutton(root, text="Full Time", variable=status_var)
status_check.pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Employee", width=15, command=add_employee)
add_button.grid(row=0, column=0, padx=10)

edit_button = tk.Button(button_frame, text="Edit Employee", width=15, command=edit_employee)
edit_button.grid(row=0, column=1, padx=10)

# Display heading
display_label = tk.Label(root, text="Employee Record Display", font=("Arial", 12, "bold"), relief="ridge", borderwidth=2, padx=5, pady=5)
display_label.pack(pady=10)

# Listbox frame
list_frame = tk.Frame(root)
list_frame.pack(pady=5)

record_listbox = tk.Listbox(list_frame, width=70, height=10)
record_listbox.pack(side=tk.LEFT)

scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

record_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=record_listbox.yview)

record_listbox.bind("<<ListboxSelect>>", load_employee)

# Quit button
quit_button = tk.Button(root, text="Quit", width=15, command=exit_program)
quit_button.pack(pady=15)

# Run program
root.mainloop()