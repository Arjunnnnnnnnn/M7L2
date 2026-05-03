from tkinter import *

a = Tk()
a.title('LOGIN')
a.geometry('500x500')

def wel():
    x = e1.get()
    t = Text(a, width=45, height=5)
    t.pack(side=BOTTOM)
    t.insert(END, f'Hey {x}! Nice to meet you!\nCongratulations on making your new account!')

f = Frame(master=a, relief=GROOVE, bd=5, bg='cyan', height=240, width=400)
f.pack(side=TOP)

l1 = Label(master=f, text='Full Name', bg='blue')
l1.place(x=20, y=10)
l2 = Label(master=f, text='Email ID', bg='blue')
l2.place(x=20, y=60)
l3 = Label(master=f, text='Enter Password', bg='blue')
l3.place(x=20, y=110)

e1 = Entry(master=f)
e1.place(x=200, y=10)
e2 = Entry(master=f)
e2.place(x=200, y=60)
e3 = Entry(master=f, show='*')
e3.place(x=200, y=110)

b = Button(a, text='Create Account', height=2, width=13, command=wel, bg='grey')
b.pack(side=TOP)

a.mainloop()