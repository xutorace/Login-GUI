from tkinter import *
screen = Tk()
screen.title("Login")
screen.geometry("450x300")
screen.config(background="black")
username=Label(screen,text="username").place(x=70,y=80)
password=Label(screen,text="password").place(x=70,y=120)
enter1=Entry(screen,width=10).place(x=140,y=80)
enter2=Entry(screen,width=10,show="*").place(x=140,y=120)
button=Button(screen,text="submit").place(x=70,y=160)
exit=Button(screen,text="exit",command=screen.destroy).place(x=140,y=160)
screen.mainloop()

