from tkinter import *

top = Tk()
top.geometry("400x250")

user = Label(top, text="USERNAME").place(x=40, y=30)
password = Label(top, text="PASSWORD").place(x=40, y=70)
e1 = Entry(top).place(x=120, y=30)
e2 = Entry(top).place(x=120, y=70)
login = Button(top , text="Login" , fg="red" ).place(x=70,y=130)
top.mainloop()