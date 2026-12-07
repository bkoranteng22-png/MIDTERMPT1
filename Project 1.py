import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Employee Record System")
window.geometry("600x500")

employees = []

department = tk.StringVar()
department.set("Select Department")

status = tk.IntVar()

def add_employee():

    if name_entry.get() == "":
        messagebox.showerror("Error", "Enter employee name")
        return

    if department.get() == "Select Department":
        messagebox.showerror("Error", "Select a department")
        return

    emp_status = "Full-Time"

    if status.get() == 0:
        emp_status = "Part-Time"

    employees.append([
        name_entry.get(),
        department.get(),
        emp_status
    ])

    display_records()
    clear_fields()

def edit_employee():

    try:
        index = listbox.curselection()[0]
    except:
        messagebox.showerror("Error", "Select an employee")
        return

    emp_status = "Full-Time"

    if status.get() == 0:
        emp_status = "Part-Time"

    employees[index] = [
        name_entry.get(),
        department.get(),
        emp_status
    ]

    display_records()
    clear_fields()

def display_records():

    listbox.delete(0, tk.END)

    for employee in employees:

        listbox.insert(
            tk.END,
            employee[0] + " | " +
            employee[1] + " | " +
            employee[2]
        )

def select_employee(event):

    try:
        index = listbox.curselection()[0]

        name_entry.delete(0, tk.END)
        name_entry.insert(0, employees[index][0])

        department.set(employees[index][1])

        if employees[index][2] == "Full-Time":
            status.set(1)
        else:
            status.set(0)

    except:
        pass

def clear_fields():

    name_entry.delete(0, tk.END)

    department.set("Select Department")

    status.set(0)

def close_application():
    window.destroy()

tk.Label(window,
         text="Employee Record System",
         font=("Arial",16,"bold"),
         relief="ridge",
         borderwidth=2).pack(pady=10)

tk.Label(window,
         text="Employee Name",
         relief="groove").pack()

name_entry = tk.Entry(window, width=40)
name_entry.pack()

tk.Label(window,
         text="Department",
         relief="groove").pack(pady=5)

tk.OptionMenu(window,
              department,
              "Human Resources",
              "Finance",
              "Information Technology",
              "Marketing",
              "Operations").pack()

tk.Label(window,
         text="Employment Status",
         relief="groove").pack(pady=5)

tk.Checkbutton(window,
               text="Full-Time",
               variable=status).pack()

tk.Button(window,
          text="Add Employee",
          command=add_employee).pack(pady=5)

tk.Button(window,
          text="Edit Employee",
          command=edit_employee).pack()

tk.Label(window,
         text="Employee Record Display",
         font=("Arial",12,"bold")).pack(pady=10)

frame = tk.Frame(window)
frame.pack()

scrollbar = tk.Scrollbar(frame)

listbox = tk.Listbox(frame,
                     width=60,
                     height=10,
                     yscrollcommand=scrollbar.set)

scrollbar.config(command=listbox.yview)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.pack(side=tk.LEFT)

listbox.bind("<<ListboxSelect>>", select_employee)

tk.Button(window,
          text="Quit",
          command=close_application).pack(pady=15)

window.mainloop()