from tkinter import *

root = Tk()
root.geometry("800x800")
root.config(background="#77938d")
root.title("Login page")

logintxt=Label(root,text="LOGIN",font=("Arial",50,"bold"),bg="#77938d",fg="white")
logintxt.grid(row=0,column=0,columnspan=3,padx=200,pady=50)

enteru=Label(root,text="Enter username",font=("Arial",20),bg="#fc0303",fg="white")
enteru.grid(row=1,column=0)

username_entry=Entry(root)
username_entry.grid(row=1,column=1)

enterp=Label(root,text="Enter password",font=("Arial",20),bg="#fc0303",fg="white")
enterp.grid(row=2,column=0,pady=50)

password_entry=Entry(root)
password_entry.grid(row=2,column=1,pady=10)

root.mainloop()