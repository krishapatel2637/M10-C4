import random
from tkinter import *

window = Tk()
window.title("Password")
window.geometry("250x150")

def generate():
    n = int(e.get())
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"
    pwd = ""
    for i in range(n):
        pwd = pwd + random.choice(chars)
    l2.config(text=pwd)

l1 = Label(window, text="Enter length")
l1.pack()

e = Entry(window)
e.pack()

b = Button(window, text="Generate", command=generate)
b.pack()

l2 = Label(window, text="")
l2.pack()

window.mainloop()