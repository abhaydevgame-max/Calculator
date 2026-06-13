from tkinter import  * 

screen = Tk()
def click(event):
    global scvalue 
    
    k  = event.widget.cget("text")
    if k == "=":
        scvalue.set(eval(scvalue.get()))
    elif k=="c":
        pass
    else:
        scvalue.set(scvalue.get() + k)

scvalue = StringVar()
screen.geometry("400x500")
scvalue.set("")
t_a = Entry(screen, bg="black",textvar= scvalue, fg="white",font="lucida 50 bold")
t_a.pack(fill=X,ipadx=9 , ipady=20)
v =         ["9","8","7","/", 
             "6","5","4","*", 
             "3","2","1", "-",
             ".","0","=", "+" ]


for i in range(0,(len(v))): 
    if i%4 == 0 : 
        f = Frame(screen,bg="black")
    
    b = Button(f, text=v[i], padx= 22,pady=28, bg="black", fg="white")
    b.pack(side=LEFT, padx=22,pady=15)
    b.bind("<Button-1>",click)
    if i%3 == 0: 
        f.pack()
    else:
        pass




screen.mainloop()