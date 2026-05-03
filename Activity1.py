from tkinter import *

a=Tk()
a.geometry('200x400')
num=([9,8,7], [6,5,4], [3,2,1], ['#', 0, '*'])

for i in range(4):
    a.rowconfigure(i, weight=5)
    a.columnconfigure(i,weight=5)
    for j in range(3):
        f=Frame(master=a, relief=SUNKEN, bd=5, bg='grey')
        f.grid(row=i, column=j)
        l=Label(master=f, text=num[i][j]).pack()


a.mainloop()