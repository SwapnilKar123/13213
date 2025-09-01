from tkinter import *
from datetime import date
window = Tk()
window.title("my forst tkinter window")
window.geometry("400x300")
l1=Label(text="welcome to my first application",bg="white",fg="blue",height=1,width=300)
l2=Label(text="enter your name",bg="blue",fg="white",height=2,width=400)
name_entry=Entry()
def show ():
    name=name_entry.get()
    Message="welcome to the application\n todays date is "
    Message2="hello"+name+"\n"
    textbox.insert(END,Message2)
    textbox.insert(END,Message)
    textbox.insert(END,date.today())
textbox=Text(height=3)
b1=Button(text="begin",height=1,width=300,fg="blue",bg="white",command=show)
l1.pack()
l2.pack()
name_entry.pack()
b1.pack()
textbox.pack()


window.mainloop()