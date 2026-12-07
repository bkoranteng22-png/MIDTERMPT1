from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

window = Tk()

window.title("CCSU App")
window.geometry("500x500")
window.resizable(0, 0)
window.configure(bg="light blue")

# Read CSV File
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

# Logo
img = Image.open("logo1.png")
img = img.resize((90, 90))

logo = ImageTk.PhotoImage(img)

logoLabel = Label(window,
                  image=logo,
                  bg="light blue")

logoLabel.place(x=5, y=5)

# Output Label
lb = Label(window,
           justify="left",
           bg="light blue",
           anchor="w",
           font=("Arial", 9))

lb.place(x=120, y=210)

# Button Functions

def calendar():

    selected = data[["CalendarDate"]]

    lb.config(text=selected.to_string(index=False))

def buildings():

    selected = data[["Buildings"]]

    lb.config(text=selected.to_string(index=False))

def faculty():

    selected = data[["FacultyName"]]

    lb.config(text=selected.to_string(index=False))

def business():

    lb.config(text=
"""School of Business Departments:

- Accounting
- Finance
- Management & Organization
- Marketing
- Management Information Systems (MIS)
- Business Analytics"""
)

def mis():

    lb.config(text=
"""MIS Department Core Courses:

- Intro to MIS
- Database Management
- Systems Analysis & Design
- Business Analytics / Data Visualization
- Network & Information Security
- Project Management
- Python for Business Applications"""
)

# Row 1 Buttons

Button(window,
       text="Calendar",
       bg="blue",
       fg="white",
       command=calendar).place(x=60, y=120)

Button(window,
       text="Buildings",
       bg="blue",
       fg="white",
       command=buildings).place(x=140, y=120)

Button(window,
       text="Faculty",
       bg="blue",
       fg="white",
       command=faculty).place(x=230, y=120)

# Row 2 Buttons

Button(window,
       text="School of Business",
       bg="blue",
       fg="white",
       command=business).place(x=60, y=160)

Button(window,
       text="MIS Department",
       bg="blue",
       fg="white",
       command=mis).place(x=185, y=160)

window.mainloop()