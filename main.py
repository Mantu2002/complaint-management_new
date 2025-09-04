#!/usr/bin/python3
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import Text
from tkinter.messagebox import showinfo, showerror
from db import DBConnect
from listComp import ListComp

# Config
conn = DBConnect()
root = tb.Window(themename="superhero")
root.title('Complaint Management System')

# Center the window on screen
# Open full screen (maximized)
try:
    root.state("zoomed")          # Works on Windows
except:
    root.attributes("-zoomed", True)  # Works on Linux/Mac

root.minsize(800, 600)  # prevent collapsing too small

# Main Frame with grid
main_frame = tb.Frame(root, padding=20)
main_frame.grid(row=0, column=0, sticky="nsew")

# Make rows/cols expandable
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
for i in range(4):   # 4 rows of form
    main_frame.grid_rowconfigure(i, weight=1)
for j in range(3):   # 3 columns
    main_frame.grid_columnconfigure(j, weight=1)

# Labels
tb.Label(main_frame, text="Full Name:", bootstyle="info").grid(row=0, column=0, sticky=E, padx=5, pady=5)
tb.Label(main_frame, text="Gender:", bootstyle="info").grid(row=1, column=0, sticky=E, padx=5, pady=5)
tb.Label(main_frame, text="Phone:", bootstyle="info").grid(row=2, column=0, sticky=E, padx=5, pady=5)
tb.Label(main_frame, text="Comment:", bootstyle="info").grid(row=3, column=0, sticky=NE, padx=5, pady=5)

# Entries
fullname = tb.Entry(main_frame, font=('Segoe UI', 12))
fullname.grid(row=0, column=1, columnspan=2, sticky="ew", padx=5, pady=5)

SpanGender = tb.StringVar()
tb.Radiobutton(main_frame, text="Male", value="male", variable=SpanGender, bootstyle="success").grid(row=1, column=1, sticky=W, padx=5)
tb.Radiobutton(main_frame, text="Female", value="female", variable=SpanGender, bootstyle="danger").grid(row=1, column=2, sticky=W, padx=5)

phone = tb.Entry(main_frame, font=('Segoe UI', 12))
phone.grid(row=2, column=1, columnspan=2, sticky="ew", padx=5, pady=5)

comment = Text(main_frame, font=('Segoe UI', 12), wrap="word")
comment.grid(row=3, column=1, columnspan=2, sticky="nsew", padx=5, pady=5)

# Buttons Frame
btn_frame = tb.Frame(root, padding=10)
btn_frame.grid(row=1, column=0, sticky="ew")

btn_frame.grid_columnconfigure(0, weight=1)  # empty space left
btn_frame.grid_columnconfigure(1, weight=0)  # button
btn_frame.grid_columnconfigure(2, weight=0)  # button
btn_frame.grid_columnconfigure(3, weight=1)  # empty space right

BuSubmit = tb.Button(btn_frame, text="Submit Now", bootstyle="success-outline", width=15)
BuSubmit.grid(row=0, column=1, padx=10)

BuList = tb.Button(btn_frame, text="View Complaints", bootstyle="info-outline", width=15)
BuList.grid(row=0, column=2, padx=10)

# Save Function
def SaveData():
    if not fullname.get() or not SpanGender.get() or not phone.get() or not comment.get(1.0, 'end').strip():
        showerror("Error", "All fields are required!")
        return

    msg = conn.Add(fullname.get(), SpanGender.get(), phone.get(), comment.get(1.0, 'end').strip())
    fullname.delete(0, 'end')
    phone.delete(0, 'end')
    comment.delete(1.0, 'end')
    showinfo("Success", msg)

def ShowList():
    ListComp(root)

BuSubmit.config(command=SaveData)
BuList.config(command=ShowList)

root.mainloop()
