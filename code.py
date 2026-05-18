from tkinter import *
from PIL import Image, ImageTk

window=Tk()
window.title('image')
window.geometry('400x400')


upload = Image.open("sun.jpg")
image= ImageTk.PhotoImage(upload)


label=Label(window,image=image,height=350,width=300)
label.place(x=50,y=0)

label2=Label(window,text="this is how you add image in thinter Window")
label2.place(x=40,y=360)
window.mainloop()


