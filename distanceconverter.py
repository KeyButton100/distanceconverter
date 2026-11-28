from tkinter import *
import time
from tkinter.ttk import *
root=Tk()
root.geometry("400x340")
root.title("Distance Converter")
Label(root, text="Enter Miles:").pack(pady=10)
#Label(root, text="Enter Weight:").place(x=20, y=50)
#Label(root, text="Enter Height:").place(x=20, y=120)
D=Entry(root, validate= "focusin")
D.pack(pady=10)
#H=Entry(root, validate= "focusin")
#H.place(x=120, y=120)
Button(root, text="Convert").pack(pady=10)
dunit=StringVar()
#ace(x=200, y=50)
root.mainloop()